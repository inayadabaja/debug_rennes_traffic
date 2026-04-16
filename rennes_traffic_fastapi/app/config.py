from pathlib import Path
from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Rennes Traffic Monitoring"
    app_version: str = "1.0.0"
    debug: bool = False
    traffic_api_url: str = (
        "https://data.rennesmetropole.fr/api/explore/v2.1/catalog/datasets/"
        "etat-du-trafic-en-temps-reel/exports/json?lang=fr&timezone=Europe%2FParis"
    )
    request_timeout_seconds: int = 10
    logs_dir: Path = Path("logs")
    error_log_filename: str = "errors.log"
    metrics_enabled: bool = True
    alert_response_time_seconds: float = 2.0
    alert_error_rate_threshold: float = 0.10
    alert_consecutive_failures: int = 3
    fallback_data_file: Path = Path("data/sample_traffic.json")


settings = Settings()
