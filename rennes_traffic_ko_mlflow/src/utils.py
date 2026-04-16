import numpy as np
import plotly.express as px


CATEGORY_MAP = {0: "Libre", 1: "Dense", 2: "Bloqué"}


def create_figure(data):
    fig_map = px.scatter_mapbox(
        data,
        title="Traffic en temps réel",
        color="traffic",
        lat="lat",
        lon="lon",
        color_discrete_map={"freeFlow": "green", "heavy": "orange", "congested": "red"},
        zoom=10,
        height=500,
        mapbox_style="carto-positron",
    )
    return fig_map


def prediction_from_model(model, hour_to_predict):
    hour = int(hour_to_predict)
    input_dim = int(model.input_shape[1])

    if input_dim != 24:
        raise ValueError(
            f"Dimension d'entrée du modèle inattendue: {input_dim}. Valeur attendue: 24."
        )
    if hour < 0 or hour > 23:
        raise ValueError(f"Heure invalide: {hour}. Valeur attendue entre 0 et 23.")

    input_pred = np.zeros(input_dim, dtype=np.float32)
    input_pred[hour] = 1.0

    probabilities = model.predict(np.array([input_pred]), verbose=0)[0]
    cat_predict = int(np.argmax(probabilities))
    confidence = float(np.max(probabilities))
    return cat_predict, confidence
