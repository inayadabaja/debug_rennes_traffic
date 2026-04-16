# Rennes Traffic KO - version avec monitoring MLflow

## Installation

```bash
python -m venv venv
# Windows
venv\Scripts\activate
pip install -r requirements.txt
```

## Lancement de l'application

```bash
python app.py
```

Application Flask:
- http://127.0.0.1:5000/
- http://127.0.0.1:5000/stats

## Lancement de l'interface MLflow

Dans un second terminal, à la racine du projet:

```bash
mlflow ui --backend-store-uri ./mlruns
```

Puis ouvrir:
- http://127.0.0.1:5000 si le port 5000 est libre pour MLflow
- sinon, par exemple:

```bash
mlflow ui --backend-store-uri ./mlruns --port 5001
```

## Événements loggés dans MLflow

- requêtes HTTP
- alertes de temps de réponse
- alertes de taux d'erreur
- alertes d'erreurs consécutives
- récupération des données externes
- prédictions du modèle
