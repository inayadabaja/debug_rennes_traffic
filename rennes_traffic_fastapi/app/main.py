from __future__ import annotations

from pathlib import Path
import pandas as pd

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from prometheus_fastapi_instrumentator import Instrumentator

from app.config import settings
from app.logging_config import logger
from app.monitoring import MetricsMiddleware, monitoring_state
from app.services.data_service import TrafficDataService
from app.services.prediction_service import TrafficPredictor
from app.services.visualization_service import create_traffic_figure

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app = FastAPI(title=settings.app_name, version=settings.app_version)
app.add_middleware(MetricsMiddleware)
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

if settings.metrics_enabled:
    Instrumentator().instrument(app).expose(app, endpoint="/metrics")

data_service = TrafficDataService()
predictor = TrafficPredictor()


def filter_dataframe_by_hour(df, hour: int):
    if df is None or df.empty:
        return df

    filtered_df = df.copy()
    filtered_df["datetime"] = pd.to_datetime(filtered_df["datetime"], errors="coerce")
    filtered_df = filtered_df.dropna(subset=["datetime"])
    filtered_df = filtered_df[filtered_df["datetime"].dt.hour == hour]

    return filtered_df

@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.error("Erreur non gérée sur %s: %s", request.url.path, exc, exc_info=True)
    return JSONResponse(status_code=500, content={"detail": "Erreur interne du serveur"})


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    df = data_service.get_dataframe()
    selected_hour = 0
    filtered_df = filter_dataframe_by_hour(df, selected_hour)

    no_data_for_hour = filtered_df.empty
    map_df = df if no_data_for_hour else filtered_df

    fig = create_traffic_figure(map_df)
    graph_html = fig.to_html(full_html=False, include_plotlyjs=True)
    prediction = predictor.predict(selected_hour, df)

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "graph_html": graph_html,
            "text_pred": prediction.label,
            "color_pred": prediction.color,
            "prediction_details": prediction.details,
            "hours": list(range(24)),
            "selected_hour": selected_hour,
            "no_data_for_hour": no_data_for_hour,
        },
    )


@app.post("/predict", response_class=HTMLResponse)
async def predict(request: Request, hour: int = Form(...)):
    df = data_service.get_dataframe()
    filtered_df = filter_dataframe_by_hour(df, hour)

    no_data_for_hour = filtered_df.empty

    # fallback : si pas de données pour l'heure choisie, on remet toutes les données
    map_df = df if no_data_for_hour else filtered_df

    fig = create_traffic_figure(map_df)
    graph_html = fig.to_html(full_html=False, include_plotlyjs=True)
    prediction = predictor.predict(hour, df)

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "graph_html": graph_html,
            "text_pred": prediction.label,
            "color_pred": prediction.color,
            "prediction_details": prediction.details,
            "hours": list(range(24)),
            "selected_hour": hour,
            "no_data_for_hour": no_data_for_hour,
        },
    )

@app.get("/health")
async def healthcheck():
    return {
        "status": "ok",
        "app": settings.app_name,
        "version": settings.app_version,
        "alerts": monitoring_state.alert_flags(),
    }


@app.get("/stats")
async def stats():
    df = data_service.get_dataframe()
    traffic_distribution = {} if df.empty else df["traffic"].value_counts().to_dict()
    return {
        "monitoring": monitoring_state.summary(),
        "traffic_distribution": traffic_distribution,
        "current_records": int(len(df)),
    }


@app.get("/api/traffic")
async def api_traffic():
    df = data_service.get_dataframe()
    return {"records": df.to_dict(orient="records"), "count": int(len(df))}