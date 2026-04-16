from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd
import requests

from app.config import settings
from app.logging_config import logger
from app.monitoring import monitoring_state


class TrafficDataService:
    def __init__(self, url: str | None = None, fallback_file: Path | None = None) -> None:
        self.url = url or settings.traffic_api_url
        self.fallback_file = fallback_file or settings.fallback_data_file

    def fetch_raw(self) -> list[dict[str, Any]]:
        try:
            response = requests.get(self.url, timeout=settings.request_timeout_seconds)
            response.raise_for_status()
            payload = response.json()
            monitoring_state.data_refresh_success += 1
            return payload
        except Exception as exc:
            monitoring_state.data_refresh_failures += 1
            logger.error("API Rennes indisponible, bascule vers les données locales: %s", exc, exc_info=True)
            return self._load_fallback_data()

    def _load_fallback_data(self) -> list[dict[str, Any]]:
        with open(self.fallback_file, "r", encoding="utf-8") as fh:
            return json.load(fh)

    @staticmethod
    def _extract_coordinates(point: Any) -> tuple[float | None, float | None]:
        if isinstance(point, dict):
            lat = point.get("lat") or point.get("latitude") or point.get("latitute")
            lon = point.get("lon") or point.get("lng") or point.get("longitude")
            return lat, lon
        return None, None

    def normalize(self, rows: list[dict[str, Any]]) -> pd.DataFrame:
        records = []
        for item in rows:
            point = item.get("geo_point_2d") or item.get("geopoint") or {}
            lat, lon = self._extract_coordinates(point)
            traffic = item.get("trafficStatus") or item.get("traffic_status") or item.get("trafficstatus")
            record = {
                "datetime": item.get("datetime"),
                "traffic": traffic,
                "average_vehicle_speed": item.get("averageVehicleSpeed") or item.get("averagevehiclespeed"),
                "travel_time": item.get("travelTime") or item.get("traveltime"),
                "lat": lat,
                "lon": lon,
            }
            records.append(record)

        df = pd.DataFrame(records)
        if df.empty:
            return df

        df = df.dropna(subset=["traffic", "lat", "lon"])
        df = df[df["traffic"] != "unknown"]
        df["average_vehicle_speed"] = pd.to_numeric(df["average_vehicle_speed"], errors="coerce")
        df["travel_time"] = pd.to_numeric(df["travel_time"], errors="coerce")
        return df.reset_index(drop=True)

    def get_dataframe(self) -> pd.DataFrame:
        raw = self.fetch_raw()
        return self.normalize(raw)
