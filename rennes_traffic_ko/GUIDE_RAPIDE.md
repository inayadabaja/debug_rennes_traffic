# 🚀 GUIDE RAPIDE DE DÉMARRAGE

## 📥 Vous avez reçu ces fichiers :

1. **LIVRABLE_STORY4_MONITORING_DEBUGGING.docx** ← Document Word à rendre (5 pages)
2. **DOCUMENTATION_BUGS.md** ← Documentation technique détaillée
3. **PROJET_FINALISE.md** ← Ce récapitulatif complet
4. **rennes_traffic_corrected.tar.gz** ← Archive du code complet

---

## ⚡ DÉMARRAGE EN 3 MINUTES

### Étape 1 : Extraire le code
```bash
tar -xzf rennes_traffic_corrected.tar.gz
cd rennes_traffic_ko
```

### Étape 2 : Installer les dépendances
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### Étape 3 : Lancer l'application
```bash
python app.py
```

**👉 Ouvrir dans le navigateur** : http://127.0.0.1:5000

---

## 🎯 CE QUE VOUS DEVEZ FAIRE

### ✅ Immédiatement

1. **Tester l'application localement**
   ```bash
   cd rennes_traffic_ko
   python test_app.py
   ```

2. **Vérifier que tout fonctionne**
   - L'application démarre sans erreur
   - La carte s'affiche
   - Les prédictions fonctionnent
   - Les logs sont créés dans `logs/`

### ✅ Avant la deadline

3. **Créer votre repository GitHub**
   - Aller sur https://github.com
   - Créer un nouveau repository PUBLIC
   - Nommer : `rennes-traffic-corrected` (ou votre choix)

4. **Pusher le code**
   ```bash
   cd rennes_traffic_ko
   git init
   git add .
   git commit -m "feat: Application corrigée avec monitoring et logging"
   git remote add origin https://github.com/VOTRE_USERNAME/rennes-traffic-corrected.git
   git branch -M main
   git push -u origin main
   ```

5. **Soumettre les livrables**
   - Document Word : `LIVRABLE_STORY4_MONITORING_DEBUGGING.docx`
   - Lien GitHub : URL de votre repository

---

## 📋 CHECKLIST DE SOUMISSION

Avant de soumettre, vérifiez :

- [ ] L'application fonctionne localement (testée avec test_app.py)
- [ ] Le code est pushé sur GitHub en mode PUBLIC
- [ ] Le README.md est visible sur GitHub
- [ ] Le document Word est rempli et relu
- [ ] Vous avez le lien de votre repository GitHub
- [ ] Tous les bugs sont corrigés (8/8)

---

## 🆘 PROBLÈMES FRÉQUENTS

### "ModuleNotFoundError"
→ Installer les dépendances : `pip install -r requirements.txt`

### "model.h5 not found"
→ Vous devez être dans le dossier `rennes_traffic_ko`

### "Port 5000 already in use"
→ Changer le port dans app.py : `app.run(debug=True, port=5001)`

### MLFlow ne démarre pas
→ Normal, il se configure automatiquement au premier lancement de l'app

---

## 📊 DÉMONSTRATION RAPIDE

### Tester la carte en temps réel
1. Lancer `python app.py`
2. Ouvrir http://127.0.0.1:5000
3. Voir la carte avec les points de trafic

### Tester les prédictions
1. Sélectionner une heure (ex: 18h)
2. Cliquer "Envoyer"
3. Voir la prédiction (Libre/Dense/Bloqué)

### Voir les statistiques
1. Ouvrir http://127.0.0.1:5000/stats
2. Voir les métriques en temps réel

### Voir les logs
```bash
cat logs/rennes_traffic_20260416.log
```

---

## 🎓 POUR VOTRE SOUTENANCE

### Points à présenter (5-10 min)

1. **Contexte** (1 min)
   - Application de trafic Rennes avec bugs volontaires
   - Mission : débugger + ajouter monitoring

2. **Bugs identifiés** (2 min)
   - 8 bugs trouvés et corrigés
   - Montrer 2-3 exemples concrets
   - Méthodologie d'identification

3. **Monitoring** (2 min)
   - MLFlow pour tracking
   - 3 types d'alertes automatiques
   - Démo du dashboard

4. **Journalisation** (1 min)
   - Logs ERROR uniquement
   - Format avec horodatage
   - Montrer un fichier de log

5. **Démo live** (2-3 min)
   - Lancer l'application
   - Montrer la carte
   - Faire une prédiction
   - Montrer /stats

6. **Conclusion** (1 min)
   - Compétences C20 et C21 validées
   - Application production-ready

---

## 📞 CONTACTS UTILES

- **Documentation MLFlow** : https://mlflow.org/docs/latest/
- **API Rennes Métropole** : https://data.rennesmetropole.fr/
- **Python Logging** : https://docs.python.org/3/library/logging.html

---

## 🎉 VOUS ÊTES PRÊT !

Tout le travail est fait. Il vous suffit de :
1. Tester localement
2. Pusher sur GitHub
3. Soumettre les livrables

**Bon courage pour votre soutenance ! 🚀**

---

_Date : 16 avril 2026_  
_Projet : Story 4 - E5 Développeur IA_  
_Status : ✅ COMPLET_
