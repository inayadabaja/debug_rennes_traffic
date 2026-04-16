# Rennes Traffic KO - Refonte Story 4 en FastAPI

Ce projet repart du dépôt pédagogique `dahanifernando/rennes_traffic_ko` et propose une **refonte complète** conforme à la Story 4 :

- débogage du projet initial ;
- migration de l'application web vers **FastAPI** ;
- mise en place d'un **monitoring applicatif** avec métriques Prometheus ;
- journalisation des **erreurs uniquement** avec horodatage via `logging` ;
- endpoints dédiés au suivi de santé et aux statistiques.

## 1. Incidents identifiés dans le dépôt source

Le dépôt initial contient plusieurs anomalies bloquantes ou à effets indésirables :

1. `app.py`
   - appel incohérent de la fonction de prédiction ;
   - `graph_json = fig_map.to_json` sans parenthèses dans la branche GET ;
   - récupération des données au chargement global du module ;
   - nom de template incohérent (`home.html` alors que le dépôt contient `index.html`).
2. `src/get_data.py`
   - parenthèse manquante dans le filtrage final ;
   - faute dans `latitude`/`lattitude` ;
   - mélange de noms de champs (`traffic_status`, `trafficstatus`, `trafficStatus`) ;
   - absence de gestion d'erreur réseau.
3. `src/utils.py`
   - syntaxe Plotly invalide (`zoom=10 height=500`) ;
   - signature de fonction de prédiction incohérente avec l'appel de `app.py`.

## 2. Architecture proposée

- `app/main.py` : point d'entrée FastAPI
- `app/services/data_service.py` : récupération et normalisation des données
- `app/services/prediction_service.py` : prédiction robuste avec fallback
- `app/services/visualization_service.py` : génération de la carte Plotly
- `app/monitoring.py` : métriques métier et alertes applicatives
- `app/logging_config.py` : configuration du logging des erreurs
- `data/sample_traffic.json` : jeu de secours hors-ligne
- `tests/` : test minimal de normalisation

## 3. Monitorage mis en place

### Endpoints

- `/health` : état de santé de l'application
- `/stats` : synthèse des métriques internes et distribution du trafic
- `/metrics` : métriques Prometheus exposées pour scraping
- `/api/traffic` : données normalisées de trafic

### Principales fonctions de monitorage

- comptage des requêtes ;
- calcul du temps moyen de réponse ;
- calcul du taux d'erreur ;
- suivi des erreurs consécutives ;
- suivi du nombre de prédictions ;
- suivi des succès/échecs de récupération des données ;
- exposition des métriques HTTP pour Prometheus.

## 4. Seuils d'alerte retenus

- **temps moyen de réponse > 2 secondes** ;
- **taux d'erreur > 10 %** ;
- **3 erreurs consécutives**.

Ces alertes sont exposées dans `/health` et `/stats`.

## 5. Journalisation

La journalisation est réalisée avec le module standard `logging` et `RotatingFileHandler`.

- fichier : `logs/errors.log`
- niveau : `ERROR`
- contenu : horodatage, niveau, module, message, stack trace
- rotation : 1 Mo, conservation des 5 derniers fichiers

## 6. Lancer le projet

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Puis ouvrir :

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/stats`
- `http://127.0.0.1:8000/metrics`

## 7. Tests

```bash
pytest
```

## 8. Publication GitHub attendue pour l'E5

Pour le livrable final :

1. créer un dépôt public sur votre profil GitHub ;
2. pousser ce projet ;
3. ajouter des captures d'écran de `/`, `/health`, `/stats` et `/metrics` ;
4. documenter les incidents, leur résolution, les tests menés et le périmètre impacté.
