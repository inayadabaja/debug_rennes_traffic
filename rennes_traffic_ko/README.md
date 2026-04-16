# Rennes Traffic - Application de Surveillance du Trafic

## ⚠️ Avertissement / Warning

**FR**: Le code présent dans ce repo est une version corrigée d'un projet éducatif. Ce repo sert dans un cadre didactique pour l'apprentissage du debugging, du monitoring et de la journalisation d'applications IA.

**EN**: The code in this repo is a corrected version of an educational project. This repo is for educational purposes only, focusing on debugging, monitoring, and logging of AI applications.

---

## 📋 Description

Application Flask de surveillance en temps réel du trafic routier de Rennes Métropole avec prédictions basées sur l'IA.

### Fonctionnalités principales
- 🗺️ Carte interactive du trafic en temps réel
- 🤖 Prédictions d'embouteillages par heure (modèle ML)
- 📊 Monitoring avec MLFlow
- 📝 Journalisation des erreurs avec horodatage
- 🚨 Système d'alertes automatiques

---

## 🛠️ Installation

### Prérequis
- Python 3.8+
- pip

### Étapes

1. **Cloner le repository**
```bash
git clone https://github.com/votre-username/rennes_traffic_ko.git
cd rennes_traffic_ko
```

2. **Créer un environnement virtuel (recommandé)**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

---

## 🚀 Utilisation

### Lancer l'application
```bash
python app.py
```

L'application sera accessible à l'adresse: `http://127.0.0.1:5000`

### Accéder aux statistiques de monitoring
```
http://127.0.0.1:5000/stats
```

### Visualiser le dashboard MLFlow
```bash
mlflow ui
```
Puis ouvrir: `http://127.0.0.1:5000`

---

## 📊 Architecture

```
rennes_traffic_ko/
├── app.py                      # Application Flask principale
├── model.h5                    # Modèle ML pré-entraîné
├── requirements.txt            # Dépendances Python
├── src/
│   ├── get_data.py            # Récupération données API
│   ├── utils.py               # Fonctions utilitaires
│   ├── monitoring.py          # Système de monitoring MLFlow
│   └── logging_config.py      # Configuration journalisation
├── templates/
│   └── index.html             # Interface web
├── logs/                      # Fichiers de journalisation
└── mlruns/                    # Données de tracking MLFlow
```

---

## 🐛 Bugs Corrigés

### Version originale (bugguée)
Le code original contenait **8 bugs volontaires** :

1. **Indentation manquante** (get_data.py:27)
2. **Parenthèse manquante** (get_data.py:30)
3. **Virgule manquante** (utils.py:16)
4. **Faute de frappe: 'lattitude'** (get_data.py:16)
5. **Faute de frappe: 'longitude'** (get_data.py:17)
6. **Appel méthode sans ()** (app.py:37)
7. **Paramètre manquant** (app.py:28)
8. **Nom template incorrect** (app.py:32)

### Version corrigée
✅ Tous les bugs ont été identifiés et corrigés  
✅ Code fonctionnel et testé  
✅ Documentation complète des corrections

Voir `DOCUMENTATION_BUGS.md` pour le détail complet.

---

## 📝 Système de Journalisation

### Configuration
- **Niveau**: ERROR uniquement
- **Format**: `[TIMESTAMP] [NIVEAU] [MODULE] - MESSAGE`
- **Fichier**: `logs/rennes_traffic_YYYYMMDD.log`
- **Rotation**: 10 MB max, 5 fichiers de backup
- **Horodatage**: Format ISO 8601

### Exemple de log
```
[2026-04-14 10:30:45] [ERROR] [rennes_traffic.app.index] - Erreur lors du chargement des données: Connection timeout
```

---

## 📈 Système de Monitoring (MLFlow)

### Métriques trackées
- **Requêtes HTTP**
  - Nombre total de requêtes
  - Temps de réponse
  - Codes de statut
  - Taux d'erreur

- **Prédictions ML**
  - Nombre de prédictions
  - Distribution par catégorie
  - Confiance du modèle

- **Données API**
  - Succès/échec de récupération
  - Nombre de points de données

### Seuils d'alerte
- ⚠️ **Temps de réponse**: > 5 secondes
- ⚠️ **Taux d'erreur**: > 10%
- 🚨 **Erreurs consécutives**: ≥ 3

### Alertes automatiques
Le système génère automatiquement des alertes dans la console et dans MLFlow lorsque les seuils sont dépassés.

---

## 🔧 API Utilisée

**Rennes Métropole - Trafic en temps réel**
```
https://data.rennesmetropole.fr/api/explore/v2.1/catalog/datasets/etat-du-trafic-en-temps-reel/exports/json
```

### Structure des données
- `datetime`: Horodatage
- `traffic_status`: État du trafic (freeFlow, heavy, congested)
- `geo_point_2d`: Coordonnées GPS (lat, lon)
- `averagevehiclespeed`: Vitesse moyenne
- `traveltime`: Temps de trajet

---

## 🧪 Tests

### Test manuel de l'application

1. **Vérifier le chargement de la page**
```bash
curl http://127.0.0.1:5000/
```

2. **Tester une prédiction**
- Ouvrir l'interface web
- Sélectionner une heure (0-23)
- Cliquer sur "Envoyer"
- Vérifier l'affichage de la prédiction

3. **Vérifier les statistiques**
```bash
curl http://127.0.0.1:5000/stats
```

### Vérification des logs
```bash
cat logs/rennes_traffic_$(date +%Y%m%d).log
```

---

## 📚 Documentation Complémentaire

- [MLFlow Documentation](https://mlflow.org/docs/latest/index.html)
- [Flask Logging](https://flask.palletsprojects.com/en/3.0.x/logging/)
- [Python Logging Module](https://docs.python.org/3/library/logging.html)
- [API Rennes Métropole](https://data.rennesmetropole.fr/)

---

## 👨‍🎓 Projet Pédagogique

**Compétences visées**:
- C20: Surveiller une application IA (monitoring, journalisation)
- C21: Résoudre les incidents techniques (debugging, documentation)

**Contexte**: Story 4 - Cas Pratique E5

---

## 📄 Licence

Ce projet est à usage éducatif uniquement.

---

## 👤 Auteur

Projet corrigé et enrichi dans le cadre de la formation E5 - Développeur IA

---

## 🔗 Liens utiles

- Repository original (buggué): [dahanifernando/rennes_traffic_ko](https://github.com/dahanifernando/rennes_traffic_ko)
- Documentation des bugs: `DOCUMENTATION_BUGS.md`

---

**Dernière mise à jour**: 14 avril 2026

