# Guide d'Installation et de Déploiement
## Application Rennes Traffic - Version Corrigée

---

## 📦 Préparation pour GitHub

### 1. Créer votre repository GitHub

1. Allez sur [GitHub](https://github.com) et connectez-vous
2. Cliquez sur le bouton **"New"** pour créer un nouveau repository
3. Nommez-le : `rennes-traffic-corrected` (ou autre nom de votre choix)
4. Ajoutez une description : "Application de surveillance du trafic de Rennes avec monitoring MLFlow et journalisation"
5. Choisissez **"Public"**
6. Ne cochez PAS "Add a README" (on a déjà le nôtre)
7. Cliquez sur **"Create repository"**

### 2. Pusher le code vers GitHub

Dans votre terminal, depuis le répertoire du projet :

```bash
cd /home/claude/rennes_traffic_ko

# Initialiser git si pas déjà fait
git init

# Ajouter tous les fichiers
git add .

# Premier commit
git commit -m "feat: Application corrigée avec monitoring MLFlow et journalisation

- Correction de 8 bugs (syntaxe, conception, silencieux)
- Ajout système de monitoring MLFlow avec alertes automatiques
- Ajout système de journalisation avec horodatage
- Documentation complète des bugs et solutions
- Tests validés"

# Lier au repository GitHub (remplacer VOTRE_USERNAME)
git remote add origin https://github.com/VOTRE_USERNAME/rennes-traffic-corrected.git

# Pousser le code
git branch -M main
git push -u origin main
```

### 3. Fichiers à inclure dans le repository

✅ **Fichiers source** :
- `app.py` (corrigé)
- `src/get_data.py` (corrigé)
- `src/utils.py` (corrigé)
- `src/monitoring.py` (nouveau)
- `src/logging_config.py` (nouveau)

✅ **Configuration** :
- `requirements.txt`
- `README.md`

✅ **Ressources** :
- `model.h5`
- `templates/index.html`

✅ **Documentation** :
- `DOCUMENTATION_BUGS.md`

❌ **À NE PAS inclure** (créer un `.gitignore`) :
- `logs/` (fichiers de log)
- `mlruns/` (données MLFlow - trop volumineux)
- `__pycache__/`
- `*.pyc`
- `venv/`
- `.env`

---

## 🔧 Installation pour utilisation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)
- Git

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone https://github.com/VOTRE_USERNAME/rennes-traffic-corrected.git
cd rennes-traffic-corrected
```

2. **Créer un environnement virtuel**
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Lancer l'application**
```bash
python app.py
```

5. **Accéder à l'application**
- Ouvrir le navigateur : `http://127.0.0.1:5000`
- Page de stats : `http://127.0.0.1:5000/stats`

6. **Visualiser le dashboard MLFlow** (optionnel)
```bash
mlflow ui
```
Puis ouvrir : `http://127.0.0.1:5000`

---

## 🎯 Utilisation

### Interface principale
1. La carte s'affiche automatiquement avec le trafic en temps réel
2. Utilisez le menu déroulant pour choisir une heure (0-23h)
3. Cliquez sur "Envoyer" pour obtenir une prédiction
4. La prédiction s'affiche en vert/orange/rouge selon l'état prédit

### Monitoring
- Consultez `/stats` pour voir les métriques en temps réel
- Lancez `mlflow ui` pour le dashboard complet
- Les logs sont dans `logs/rennes_traffic_YYYYMMDD.log`

---

## 📁 Créer le fichier .gitignore

Créez un fichier `.gitignore` à la racine du projet :

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
ENV/
env/

# Logs
logs/
*.log

# MLFlow
mlruns/
mlartifacts/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Environment
.env
.env.local
```

---

## 🧪 Tests recommandés avant de pousser

```bash
# Vérifier que l'application démarre sans erreur
python app.py

# Dans un autre terminal, tester l'accès
curl http://127.0.0.1:5000/

# Tester les stats
curl http://127.0.0.1:5000/stats

# Vérifier qu'un fichier de log est créé
ls -la logs/
```

---

## 📊 Structure finale du repository GitHub

```
rennes-traffic-corrected/
├── .gitignore
├── README.md
├── DOCUMENTATION_BUGS.md
├── requirements.txt
├── app.py
├── model.h5
├── src/
│   ├── __init__.py
│   ├── get_data.py
│   ├── utils.py
│   ├── monitoring.py
│   └── logging_config.py
└── templates/
    └── index.html
```

---

## 🎓 Livrables pour l'évaluation

### Sur GitHub
✅ Repository public avec le code corrigé et fonctionnel

### À rendre séparément
✅ `LIVRABLE_STORY4_MONITORING_DEBUGGING.docx` (document Word de 5+ pages)
✅ `DOCUMENTATION_BUGS.md` (documentation technique des bugs)

### Lien à fournir
📎 URL du repository GitHub : `https://github.com/VOTRE_USERNAME/rennes-traffic-corrected`

---

## ⚠️ Checklist finale avant soumission

- [ ] Tous les bugs sont corrigés
- [ ] L'application démarre sans erreur
- [ ] Le monitoring MLFlow fonctionne
- [ ] Les logs sont générés correctement
- [ ] Le README est complet et clair
- [ ] Le `.gitignore` est créé
- [ ] Le code est pushé sur GitHub en mode public
- [ ] Le document Word est généré
- [ ] La documentation des bugs est complète

---

## 📞 Support

Pour toute question sur le code :
1. Consultez `DOCUMENTATION_BUGS.md`
2. Consultez le README.md
3. Vérifiez les logs dans `logs/`

---

**Bon courage pour votre soutenance ! 🎓**
