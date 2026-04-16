"""
Module de monitoring de l'application avec MLFlow
Surveillance des performances, métriques et tracking des prédictions
"""

import mlflow
import mlflow.keras
import time
from functools import wraps
import numpy as np
from datetime import datetime
import os

# Configuration MLFlow
MLFLOW_TRACKING_URI = "file:./mlruns"
EXPERIMENT_NAME = "rennes_traffic_monitoring"

def setup_mlflow():
    """
    Configure MLFlow pour le tracking.
    
    Returns:
        str: ID de l'expérience créée ou existante
    """
    mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)
    
    # Créer ou récupérer l'expérience
    experiment = mlflow.get_experiment_by_name(EXPERIMENT_NAME)
    if experiment is None:
        experiment_id = mlflow.create_experiment(EXPERIMENT_NAME)
    else:
        experiment_id = experiment.experiment_id
    
    mlflow.set_experiment(EXPERIMENT_NAME)
    return experiment_id

class AppMonitor:
    """
    Classe de monitoring de l'application.
    
    Fonctionnalités:
    - Tracking des requêtes HTTP
    - Mesure des temps de réponse
    - Comptage des erreurs
    - Enregistrement des prédictions du modèle
    - Alertes automatiques sur seuils
    """
    
    def __init__(self):
        self.experiment_id = setup_mlflow()
        self.request_count = 0
        self.error_count = 0
        self.prediction_count = 0
        self.response_times = []
        
        # Seuils d'alerte
        self.ALERT_ERROR_RATE = 0.1  # 10% d'erreurs
        self.ALERT_RESPONSE_TIME = 5.0  # 5 secondes
        self.ALERT_CONSECUTIVE_ERRORS = 3  # 3 erreurs consécutives
        
        self.consecutive_errors = 0
    
    def track_request(self, method, endpoint, status_code, response_time):
        """
        Enregistre une requête HTTP.
        
        Args:
            method (str): Méthode HTTP (GET, POST)
            endpoint (str): URL de l'endpoint
            status_code (int): Code de statut HTTP
            response_time (float): Temps de réponse en secondes
        """
        self.request_count += 1
        self.response_times.append(response_time)
        
        with mlflow.start_run(run_name=f"request_{self.request_count}"):
            mlflow.log_param("method", method)
            mlflow.log_param("endpoint", endpoint)
            mlflow.log_metric("status_code", status_code)
            mlflow.log_metric("response_time", response_time)
            mlflow.log_metric("total_requests", self.request_count)
        
        # Vérifier les seuils d'alerte
        self._check_response_time_alert(response_time)
        
        if status_code >= 400:
            self.error_count += 1
            self.consecutive_errors += 1
            self._check_error_rate_alert()
            self._check_consecutive_errors_alert()
        else:
            self.consecutive_errors = 0
    
    def track_prediction(self, hour, prediction_category, confidence=None):
        """
        Enregistre une prédiction du modèle.
        
        Args:
            hour (int): Heure de la prédiction (0-23)
            prediction_category (int): Catégorie prédite (0, 1, 2)
            confidence (float, optional): Score de confiance
        """
        self.prediction_count += 1
        
        with mlflow.start_run(run_name=f"prediction_{self.prediction_count}"):
            mlflow.log_param("hour", hour)
            mlflow.log_param("prediction", prediction_category)
            mlflow.log_metric("prediction_count", self.prediction_count)
            
            if confidence is not None:
                mlflow.log_metric("confidence", confidence)
            
            # Mapping des catégories
            categories = {0: "Libre", 1: "Dense", 2: "Bloqué"}
            mlflow.log_param("prediction_label", categories[prediction_category])
    
    def track_data_retrieval(self, success, data_points=0, error_msg=None):
        """
        Enregistre la récupération des données de l'API.
        
        Args:
            success (bool): Succès de la récupération
            data_points (int): Nombre de points de données récupérés
            error_msg (str, optional): Message d'erreur si échec
        """
        with mlflow.start_run(run_name="data_retrieval"):
            mlflow.log_param("success", success)
            mlflow.log_metric("data_points", data_points)
            
            if not success and error_msg:
                mlflow.log_param("error", error_msg)
                self.error_count += 1
    
    def get_statistics(self):
        """
        Calcule les statistiques de monitoring.
        
        Returns:
            dict: Statistiques de l'application
        """
        avg_response_time = np.mean(self.response_times) if self.response_times else 0
        error_rate = (self.error_count / self.request_count * 100) if self.request_count > 0 else 0
        
        return {
            "total_requests": self.request_count,
            "total_errors": self.error_count,
            "error_rate_percent": round(error_rate, 2),
            "avg_response_time": round(avg_response_time, 3),
            "total_predictions": self.prediction_count,
            "consecutive_errors": self.consecutive_errors
        }
    
    def _check_response_time_alert(self, response_time):
        """Vérifie si le temps de réponse dépasse le seuil."""
        if response_time > self.ALERT_RESPONSE_TIME:
            alert_msg = f"⚠️ ALERTE: Temps de réponse élevé: {response_time:.2f}s (seuil: {self.ALERT_RESPONSE_TIME}s)"
            print(alert_msg)
            with mlflow.start_run(run_name="alert_response_time"):
                mlflow.log_param("alert_type", "high_response_time")
                mlflow.log_metric("response_time", response_time)
                mlflow.log_param("message", alert_msg)
    
    def _check_error_rate_alert(self):
        """Vérifie si le taux d'erreur dépasse le seuil."""
        if self.request_count > 0:
            error_rate = self.error_count / self.request_count
            if error_rate > self.ALERT_ERROR_RATE:
                alert_msg = f"⚠️ ALERTE: Taux d'erreur élevé: {error_rate*100:.1f}% (seuil: {self.ALERT_ERROR_RATE*100}%)"
                print(alert_msg)
                with mlflow.start_run(run_name="alert_error_rate"):
                    mlflow.log_param("alert_type", "high_error_rate")
                    mlflow.log_metric("error_rate", error_rate)
                    mlflow.log_param("message", alert_msg)
    
    def _check_consecutive_errors_alert(self):
        """Vérifie s'il y a trop d'erreurs consécutives."""
        if self.consecutive_errors >= self.ALERT_CONSECUTIVE_ERRORS:
            alert_msg = f"🚨 ALERTE CRITIQUE: {self.consecutive_errors} erreurs consécutives détectées!"
            print(alert_msg)
            with mlflow.start_run(run_name="alert_consecutive_errors"):
                mlflow.log_param("alert_type", "consecutive_errors")
                mlflow.log_metric("consecutive_errors", self.consecutive_errors)
                mlflow.log_param("message", alert_msg)

def monitor_route(monitor):
    """
    Décorateur pour monitorer automatiquement les routes Flask.
    
    Args:
        monitor (AppMonitor): Instance du moniteur
    
    Returns:
        function: Fonction décorée
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            
            try:
                response = func(*args, **kwargs)
                status_code = 200
                return response
            except Exception as e:
                status_code = 500
                raise
            finally:
                response_time = time.time() - start_time
                from flask import request
                monitor.track_request(
                    method=request.method,
                    endpoint=request.path,
                    status_code=status_code,
                    response_time=response_time
                )
        
        return wrapper
    return decorator

# Instance globale du moniteur
monitor = AppMonitor()
