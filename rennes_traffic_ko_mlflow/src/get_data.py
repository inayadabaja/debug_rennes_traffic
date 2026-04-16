import pandas as pd
import requests


class GetData:
    def __init__(self, url: str) -> None:
        self.url = url
        response = requests.get(self.url, timeout=30)
        response.raise_for_status()
        self.data = response.json()

    def processing_one_point(self, data_dict: dict) -> pd.DataFrame:
        traffic_value = data_dict.get("trafficstatus", data_dict.get("traffic_status", "unknown"))
        geo = data_dict.get("geo_point_2d") or {}

        temp = pd.DataFrame(
            {
                "datetime": [data_dict.get("datetime")],
                "averagevehiclespeed": [data_dict.get("averagevehiclespeed")],
                "traveltime": [data_dict.get("traveltime")],
                "traffic": [traffic_value],
                "lat": [geo.get("lat")],
                "lon": [geo.get("lon")],
            }
        )
        return temp

    def __call__(self) -> pd.DataFrame:
        rows = [self.processing_one_point(item) for item in self.data]
        res_df = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
        if not res_df.empty:
            res_df = res_df[res_df["traffic"].notna()]
            res_df = res_df[res_df["traffic"] != "unknown"]
            res_df = res_df.dropna(subset=["lat", "lon"])
        return res_df
