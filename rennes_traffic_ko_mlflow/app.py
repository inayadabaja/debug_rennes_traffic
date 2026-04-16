from flask import Flask, jsonify, render_template, request
from keras.models import load_model

from src.get_data import GetData
from src.logging_config import get_logger
from src.monitoring import monitor, monitor_route
from src.utils import create_figure, prediction_from_model

DATA_URL = (
    "https://data.rennesmetropole.fr/api/explore/v2.1/catalog/datasets/"
    "etat-du-trafic-en-temps-reel/exports/json?lang=fr&timezone=Europe%2FParis"
    "&use_labels=true&delimiter=%3B"
)

app = Flask(__name__)
logger = get_logger("app")

data = None
model = None


def load_application_resources() -> None:
    global data, model

    try:
        data_retriever = GetData(url=DATA_URL)
        data = data_retriever()
        monitor.track_data_retrieval(success=True, data_points=len(data))
    except Exception as exc:
        logger.error("Erreur lors du chargement des données: %s", str(exc), exc_info=True)
        monitor.track_data_retrieval(success=False, error_msg=str(exc))
        data = None

    try:
        model = load_model("model.h5")
        input_shape = getattr(model, "input_shape", None)
        if input_shape and len(input_shape) >= 2:
            monitor.set_model_input_size(int(input_shape[1]))
    except Exception as exc:
        logger.error("Erreur lors du chargement du modèle: %s", str(exc), exc_info=True)
        model = None


load_application_resources()


@app.route("/", methods=["GET", "POST"])
@monitor_route(monitor)
def index():
    if data is None:
        logger.error("Données non disponibles pour créer la carte")
        return "Erreur: Données non disponibles", 500

    fig_map = create_figure(data)
    graph_json = fig_map.to_json()

    if request.method == "POST":
        selected_hour = request.form.get("hour", "0")

        if model is None:
            logger.error("Modèle non disponible pour la prédiction")
            return "Erreur: Modèle non disponible", 500

        try:
            predicted_class, confidence = prediction_from_model(model, selected_hour)
            monitor.track_prediction(
                hour=int(selected_hour),
                prediction_category=predicted_class,
                confidence=confidence,
            )
        except Exception as exc:
            logger.error("Erreur de prédiction: %s", str(exc), exc_info=True)
            return f"Erreur serveur: {str(exc)}", 500

        color_pred_map = {
            0: ["Prédiction : Libre", "green"],
            1: ["Prédiction : Dense", "orange"],
            2: ["Prédiction : Bloqué", "red"],
        }

        label, color = color_pred_map.get(predicted_class, ["Prédiction inconnue", "black"])
        return render_template(
            "index.html",
            graph_json=graph_json,
            text_pred=label,
            color_pred=color,
            confidence=f"{confidence:.2%}",
        )

    return render_template(
        "index.html",
        graph_json=graph_json,
        text_pred="",
        color_pred="black",
        confidence="",
    )


@app.route("/stats", methods=["GET"])
def stats():
    try:
        return jsonify(monitor.get_statistics())
    except Exception as exc:
        logger.error("Erreur lors de la récupération des stats: %s", str(exc), exc_info=True)
        return jsonify({"error": str(exc)}), 500


@app.route("/reload", methods=["POST"])
@monitor_route(monitor)
def reload_resources():
    load_application_resources()
    return jsonify({"message": "Ressources rechargées"}), 200


if __name__ == "__main__":
    logger.info("Démarrage de l'application Rennes Traffic")
    app.run(debug=True)
