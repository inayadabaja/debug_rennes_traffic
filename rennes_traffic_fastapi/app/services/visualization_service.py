from __future__ import annotations

import pandas as pd
import plotly.express as px

def create_traffic_figure(df: pd.DataFrame):
    if df is None or df.empty:
        fig = px.scatter_mapbox(
            lat=[],
            lon=[],
            title="Traffic en temps réel",
            zoom=10,
            height=500,
            mapbox_style="carto-positron",
        )
        return fig

    plot_df = df.copy()

    plot_df["lat"] = pd.to_numeric(plot_df["lat"], errors="coerce")
    plot_df["lon"] = pd.to_numeric(plot_df["lon"], errors="coerce")

    plot_df = plot_df.dropna(subset=["lat", "lon", "traffic"])

    fig = px.scatter_mapbox(
        plot_df,
        title="Traffic en temps réel",
        color="traffic",
        lat="lat",
        lon="lon",
        color_discrete_map={
            "freeFlow": "green",
            "heavy": "orange",
            "congested": "red",
        },
        zoom=10,
        height=500,
        mapbox_style="carto-positron",
    )

    # 👉 1. Centrage automatique de la carte
    fig.update_layout(
        mapbox_center={
            "lat": plot_df["lat"].mean(),
            "lon": plot_df["lon"].mean()
        }
    )

    # 👉 2. Amélioration visuelle + hover
    fig.update_traces(
        marker={"size": 9, "opacity": 0.95},
        hovertemplate="Lat: %{lat}<br>Lon: %{lon}<br>Traffic: %{marker.color}<extra></extra>"
    )

    # 👉 3. Marges propres (optionnel mais recommandé)
    fig.update_layout(
        margin={"l": 0, "r": 0, "t": 50, "b": 0}
    )

    return fig