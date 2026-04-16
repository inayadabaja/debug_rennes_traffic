"""Monitoring applicatif avec MLflow."""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from functools import wraps
from pathlib import Path
from typing import Any

import mlflow
import numpy as np
from flask import request
from werkzeug.wrappers import Response

MLFLOW_DIR = Path("mlruns").resolve()
EXPERIMENT_NAME = "rennes_traffic_monitoring"


def setup_mlflow() -> str:
    mlflow.set_tracking_uri(MLFLOW_DIR.as_uri())
    mlflow.set_experiment(EXPERIMENT_NAME)
    exp = mlflow.get_experiment_by_name(EXPERIMENT_NAME)
    if exp is None:
        raise RuntimeError("Impossible d'initialiser l'expérience MLflow.")
    return exp.experiment_id


@dataclass
class AppMonitor:
    experiment_id: str = field(default_factory=setup_mlflow)
    request_count: int = 0
    error_count: int = 0
    prediction_count: int = 0
    response_times: list[float] = field(default_factory=list)
    data_retrieval_count: int = 0
    consecutive_errors: int = 0
    model_input_size: int | None = None
    alert_error_rate: float = 0.10
    alert_response_time: float = 5.0
    alert_consecutive_errors: int = 3

    def set_model_input_size(self, input_size: int) -> None:
        self.model_input_size = input_size
        with mlflow.start_run(run_name="model_metadata"):
            mlflow.log_param("model_input_size", input_size)

    def track_request(self, method: str, endpoint: str, status_code: int, response_time: float) -> None:
        self.request_count += 1
        self.response_times.append(response_time)
        is_error = status_code >= 400

        if is_error:
            self.error_count += 1
            self.consecutive_errors += 1
        else:
            self.consecutive_errors = 0

        with mlflow.start_run(run_name=f"request_{self.request_count}"):
            mlflow.log_param("method", method)
            mlflow.log_param("endpoint", endpoint)
            mlflow.log_metric("status_code", status_code)
            mlflow.log_metric("response_time", response_time)
            mlflow.log_metric("total_requests", self.request_count)
            mlflow.log_metric("total_errors", self.error_count)
            mlflow.set_tag("event_type", "http_request")
            mlflow.set_tag("is_error", str(is_error).lower())

        self._check_response_time_alert(response_time)
        if is_error:
            self._check_error_rate_alert()
            self._check_consecutive_errors_alert()

    def track_prediction(self, hour: int, prediction_category: int, confidence: float | None = None) -> None:
        self.prediction_count += 1
        categories = {0: "Libre", 1: "Dense", 2: "Bloqué"}
        with mlflow.start_run(run_name=f"prediction_{self.prediction_count}"):
            mlflow.log_param("hour", hour)
            mlflow.log_param("prediction", prediction_category)
            mlflow.log_param("prediction_label", categories.get(prediction_category, "Inconnue"))
            mlflow.log_metric("prediction_count", self.prediction_count)
            if confidence is not None:
                mlflow.log_metric("confidence", confidence)
            if self.model_input_size is not None:
                mlflow.log_param("model_input_size", self.model_input_size)
            mlflow.set_tag("event_type", "prediction")

    def track_data_retrieval(self, success: bool, data_points: int = 0, error_msg: str | None = None) -> None:
        self.data_retrieval_count += 1
        with mlflow.start_run(run_name=f"data_retrieval_{self.data_retrieval_count}"):
            mlflow.log_param("success", success)
            mlflow.log_metric("data_points", data_points)
            mlflow.log_metric("data_retrieval_count", self.data_retrieval_count)
            mlflow.set_tag("event_type", "data_retrieval")
            if error_msg:
                mlflow.log_param("error_message", error_msg)

    def get_statistics(self) -> dict[str, Any]:
        avg_response_time = float(np.mean(self.response_times)) if self.response_times else 0.0
        error_rate = (self.error_count / self.request_count * 100) if self.request_count else 0.0
        return {
            "total_requests": self.request_count,
            "total_errors": self.error_count,
            "error_rate_percent": round(error_rate, 2),
            "avg_response_time_seconds": round(avg_response_time, 3),
            "total_predictions": self.prediction_count,
            "data_retrieval_count": self.data_retrieval_count,
            "consecutive_errors": self.consecutive_errors,
            "model_input_size": self.model_input_size,
            "alert_thresholds": {
                "response_time_seconds": self.alert_response_time,
                "error_rate_percent": self.alert_error_rate * 100,
                "consecutive_errors": self.alert_consecutive_errors,
            },
        }

    def _log_alert(self, alert_type: str, metrics: dict[str, float], message: str) -> None:
        with mlflow.start_run(run_name=f"alert_{alert_type}_{int(time.time())}"):
            mlflow.log_param("alert_type", alert_type)
            mlflow.log_param("message", message)
            for key, value in metrics.items():
                mlflow.log_metric(key, value)
            mlflow.set_tag("event_type", "alert")

    def _check_response_time_alert(self, response_time: float) -> None:
        if response_time > self.alert_response_time:
            self._log_alert(
                alert_type="high_response_time",
                metrics={"response_time": response_time},
                message=(
                    f"Temps de réponse élevé: {response_time:.2f}s "
                    f"(seuil: {self.alert_response_time:.2f}s)"
                ),
            )

    def _check_error_rate_alert(self) -> None:
        if not self.request_count:
            return
        error_rate = self.error_count / self.request_count
        if error_rate > self.alert_error_rate:
            self._log_alert(
                alert_type="high_error_rate",
                metrics={"error_rate": error_rate},
                message=(
                    f"Taux d'erreur élevé: {error_rate * 100:.2f}% "
                    f"(seuil: {self.alert_error_rate * 100:.2f}%)"
                ),
            )

    def _check_consecutive_errors_alert(self) -> None:
        if self.consecutive_errors >= self.alert_consecutive_errors:
            self._log_alert(
                alert_type="consecutive_errors",
                metrics={"consecutive_errors": float(self.consecutive_errors)},
                message=f"{self.consecutive_errors} erreurs consécutives détectées.",
            )


def _extract_status_code(response: Any) -> int:
    if isinstance(response, Response):
        return int(response.status_code)
    if isinstance(response, tuple) and len(response) >= 2 and isinstance(response[1], int):
        return int(response[1])
    return 200


def monitor_route(monitor: AppMonitor):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            status_code = 500
            try:
                response = func(*args, **kwargs)
                status_code = _extract_status_code(response)
                return response
            except Exception:
                status_code = 500
                raise
            finally:
                response_time = time.time() - start_time
                monitor.track_request(
                    method=request.method,
                    endpoint=request.path,
                    status_code=status_code,
                    response_time=response_time,
                )

        return wrapper

    return decorator


monitor = AppMonitor()
