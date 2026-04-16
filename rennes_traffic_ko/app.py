from flask import Flask, render_template, request
import plotly.graph_objs as go
import plotly.express as px
import numpy as np

from keras.models import load_model

from src.get_data import GetData
from src.utils import create_figure, prediction_from_model
from src.monitoring import monitor, monitor_route
from src.logging_config import get_logger

app = Flask(__name__)

# Configuration du logger
logger = get_logger('app')

# Chargement des données avec gestion d'erreurs
try:
    data_retriever = GetData(url="https://data.rennesmetropole.fr/api/explore/v2.1/catalog/datasets/etat-du-trafic-en-temps-reel/exports/json?lang=fr&timezone=Europe%2FBerlin&use_labels=true&delimiter=%3B")
    data = data_retriever()
    monitor.track_data_retrieval(success=True, data_points=len(data))
    logger.info(f"Données chargées avec succès: {len(data)} points")
except Exception as e:
    logger.error(f"Erreur lors du chargement des données: {str(e)}", exc_info=True)
    monitor.track_data_retrieval(success=False, error_msg=str(e))
    data = None

# Chargement du modèle avec gestion d'erreurs
try:
    model = load_model('model.h5')
    logger.info("Modèle chargé avec succès")
except Exception as e:
    logger.error(f"Erreur lors du chargement du modèle: {str(e)}", exc_info=True)
    model = None

@app.route('/', methods=['GET', 'POST'])
@monitor_route(monitor)
def index():
    
    try:
        if request.method == 'POST':
            
            if data is None:
                logger.error("Données non disponibles pour créer la carte")
                return "Erreur: Données non disponibles", 500
            
            fig_map = create_figure(data)
            graph_json = fig_map.to_json()

            selected_hour = request.form['hour']
            
            if model is None:
                logger.error("Modèle non disponible pour la prédiction")
                return "Erreur: Modèle non disponible", 500

            cat_predict = prediction_from_model(model, selected_hour)
            
            # Tracking de la prédiction
            monitor.track_prediction(hour=int(selected_hour), prediction_category=cat_predict)

            color_pred_map = {0:["Prédiction : Libre", "green"], 1:["Prédiction : Dense", "orange"], 2:["Prédiction : Bloqué", "red"]}

            return render_template('index.html', graph_json=graph_json, text_pred=color_pred_map[cat_predict][0], color_pred=color_pred_map[cat_predict][1])

        else:
            
            if data is None:
                logger.error("Données non disponibles pour créer la carte")
                return "Erreur: Données non disponibles", 500
            
            fig_map = create_figure(data)
            graph_json = fig_map.to_json()

            return render_template('index.html', graph_json=graph_json)
    
    except Exception as e:
        logger.error(f"Erreur dans la route index: {str(e)}", exc_info=True)
        return f"Erreur serveur: {str(e)}", 500

@app.route('/stats', methods=['GET'])
def stats():
    """Route pour afficher les statistiques de monitoring"""
    try:
        stats = monitor.get_statistics()
        return stats
    except Exception as e:
        logger.error(f"Erreur lors de la récupération des stats: {str(e)}", exc_info=True)
        return {"error": str(e)}, 500

if __name__ == '__main__':
    logger.info("Démarrage de l'application Rennes Traffic")
    app.run(debug=True)
