# Documentation des Bugs - Application Rennes Traffic

## Date d'analyse : 14 avril 2026
## Analyste : Étudiant E5

---

## 📋 Résumé Exécutif

L'application de surveillance du trafic de Rennes Métropole présente **7 bugs identifiés** répartis en 3 catégories :
- **Erreurs de syntaxe** : 3 bugs
- **Erreurs de conception** : 3 bugs  
- **Erreurs silencieuses** : 1 bug

---

## 🔴 BUG #1 - Erreur de syntaxe (CRITIQUE)

### Fichier concerné
`src/get_data.py` - ligne 27

### Description
**Indentation manquante** dans la boucle `for`. Le code Python est sensible à l'indentation, et la ligne 27 n'est pas correctement indentée.

### Code erroné
```python
for data_dict in self.data:
temp_df = self.processing_one_point(data_dict)  # ❌ Pas d'indentation
res_df = pd.concat([res_df, temp_df])
```

### Impact
- **Gravité** : CRITIQUE
- **Conséquence** : L'application ne peut pas démarrer
- **Erreur Python** : `IndentationError: expected an indented block`

### Solution
```python
for data_dict in self.data:
    temp_df = self.processing_one_point(data_dict)  # ✅ Indentation correcte
    res_df = pd.concat([res_df, temp_df])
```

---

## 🔴 BUG #2 - Erreur de syntaxe (CRITIQUE)

### Fichier concerné
`src/get_data.py` - ligne 30

### Description
**Parenthèse fermante manquante** dans la condition de filtrage des données.

### Code erroné
```python
res_df = res_df[res_df.traffic != 'unknown'  # ❌ Parenthèse manquante
```

### Impact
- **Gravité** : CRITIQUE
- **Conséquence** : Erreur de syntaxe bloquant l'exécution
- **Erreur Python** : `SyntaxError: invalid syntax`

### Solution
```python
res_df = res_df[res_df.traffic != 'unknown']  # ✅ Parenthèse ajoutée
```

---

## 🔴 BUG #3 - Erreur de syntaxe (CRITIQUE)

### Fichier concerné
`src/utils.py` - ligne 16

### Description
**Virgule manquante** entre les paramètres `zoom` et `height` dans la fonction `px.scatter_mapbox()`.

### Code erroné
```python
fig_map = px.scatter_mapbox(
    data,
    title="Traffic en temps réel",
    color="traffic",
    lat="lat",
    lon="lon",
    color_discrete_map={'freeFlow':'green', 'heavy':'orange', 'congested':'red'},
    zoom=10
    height=500,  # ❌ Virgule manquante après zoom=10
    mapbox_style="carto-positron"
)
```

### Impact
- **Gravité** : CRITIQUE
- **Conséquence** : Erreur de syntaxe Python
- **Erreur Python** : `SyntaxError: invalid syntax`

### Solution
```python
zoom=10,  # ✅ Virgule ajoutée
height=500,
```

---

## 🟠 BUG #4 - Erreur de conception (MAJEURE)

### Fichier concerné
`src/get_data.py` - ligne 16

### Description
**Faute de frappe** dans le nom de la clé du dictionnaire : `lattitude` au lieu de `latitude`.

### Code erroné
```python
temp['lat'] = temp.geo_point_2d.map(lambda x : x['lattitude'])  # ❌ 'lattitude'
```

### Impact
- **Gravité** : MAJEURE
- **Conséquence** : `KeyError` lors de l'extraction des coordonnées GPS
- **Erreur attendue** : `KeyError: 'lattitude'`
- **Périmètre** : Impossible d'afficher la carte car les latitudes ne sont pas extraites

### Solution
```python
temp['lat'] = temp.geo_point_2d.map(lambda x : x['lat'])  # ✅ Correction
```

**Note** : Après vérification de l'API de Rennes Métropole, la clé correcte est `lat` et non `latitude`.

---

## 🟠 BUG #5 - Erreur de conception (MAJEURE)

### Fichier concerné
`src/get_data.py` - ligne 17

### Description
**Faute de frappe** dans le nom de la clé : `longitude` au lieu de `lon`.

### Code erroné
```python
temp['lon'] = temp.geo_point_2d.map(lambda x : x['longitude'])  # ❌ 'longitude'
```

### Impact
- **Gravité** : MAJEURE
- **Conséquence** : `KeyError` lors de l'extraction des coordonnées GPS
- **Erreur attendue** : `KeyError: 'longitude'`

### Solution
```python
temp['lon'] = temp.geo_point_2d.map(lambda x : x['lon'])  # ✅ Correction
```

---

## 🟠 BUG #6 - Erreur de conception (MAJEURE)

### Fichier concerné
`app.py` - ligne 37

### Description
**Appel de méthode manquant** : `to_json` est référencé comme attribut au lieu d'être appelé comme méthode.

### Code erroné
```python
graph_json = fig_map.to_json  # ❌ Manque les parenthèses ()
```

### Impact
- **Gravité** : MAJEURE
- **Conséquence** : L'objet méthode est passé au template au lieu du JSON sérialisé
- **Symptôme** : La carte ne s'affiche pas lors du chargement initial (méthode GET)
- **Erreur dans le navigateur** : Erreur JavaScript lors du parsing

### Solution
```python
graph_json = fig_map.to_json()  # ✅ Appel de méthode avec ()
```

---

## 🟡 BUG #7 - Erreur de conception (MOYENNE)

### Fichier concerné
`src/utils.py` - ligne 22

### Description
**Paramètre manquant** dans l'appel de fonction : `prediction_from_model()` nécessite 2 paramètres mais un seul est fourni dans `app.py`.

### Code source problématique

**Dans utils.py (ligne 22)** :
```python
def prediction_from_model(model, hour_to_predict):  # ✅ 2 paramètres attendus
```

**Dans app.py (ligne 28)** :
```python
cat_predict = prediction_from_model(model)  # ❌ 1 seul paramètre fourni
```

### Impact
- **Gravité** : MOYENNE
- **Conséquence** : `TypeError` lors de la soumission du formulaire
- **Erreur attendue** : `TypeError: prediction_from_model() missing 1 required positional argument: 'hour_to_predict'`

### Solution
```python
# Dans app.py ligne 28
cat_predict = prediction_from_model(model, selected_hour)  # ✅ 2 paramètres
```

---

## 🟢 BUG #8 - Bug silencieux (MINEUR)

### Fichier concerné
`app.py` - ligne 32 et `templates/index.html`

### Description
**Incohérence de nom de template** : Le code référence `home.html` mais le fichier s'appelle `index.html`.

### Code concerné
```python
return render_template('home.html', ...)  # ❌ Fichier inexistant
```

### Impact
- **Gravité** : MINEUR (si le fichier est renommé)
- **Conséquence** : Erreur 500 si le template n'est pas trouvé
- **Erreur attendue** : `TemplateNotFound: home.html`

### Solutions possibles
**Option 1** : Renommer le template
```bash
mv templates/index.html templates/home.html
```

**Option 2** : Corriger le code (recommandé)
```python
return render_template('index.html', ...)  # ✅ Nom cohérent
```

---

## 📊 Tableau récapitulatif des bugs

| # | Fichier | Ligne | Type | Gravité | Description courte |
|---|---------|-------|------|---------|-------------------|
| 1 | get_data.py | 27 | Syntaxe | CRITIQUE | Indentation manquante |
| 2 | get_data.py | 30 | Syntaxe | CRITIQUE | Parenthèse manquante |
| 3 | utils.py | 16 | Syntaxe | CRITIQUE | Virgule manquante |
| 4 | get_data.py | 16 | Conception | MAJEURE | Clé 'lattitude' → 'lat' |
| 5 | get_data.py | 17 | Conception | MAJEURE | Clé 'longitude' → 'lon' |
| 6 | app.py | 37 | Conception | MAJEURE | Appel méthode to_json() |
| 7 | app.py | 28 | Conception | MOYENNE | Paramètre manquant |
| 8 | app.py | 32 | Silencieux | MINEUR | Nom template incorrect |

---

## 🔍 Méthodologie d'identification

### 1. Analyse statique du code
- Lecture systématique de tous les fichiers Python
- Vérification de la syntaxe et de l'indentation
- Identification des incohérences

### 2. Analyse de la logique métier
- Compréhension du flux de données
- Vérification des appels de fonctions
- Validation des paramètres

### 3. Vérification des dépendances externes
- Analyse de l'API Rennes Métropole
- Vérification des structures de données JSON
- Validation des clés de dictionnaires

---

## ✅ Plan de correction

### Ordre de priorité
1. **Bugs critiques (syntaxe)** - Bloquants pour l'exécution
2. **Bugs majeurs (conception)** - Causent des erreurs d'exécution
3. **Bugs moyens** - Fonctionnalités non opérationnelles
4. **Bugs mineurs** - Améliorations de cohérence

### Fichiers à modifier
- ✏️ `src/get_data.py` (4 corrections)
- ✏️ `src/utils.py` (1 correction)
- ✏️ `app.py` (2 corrections)

### Tests à effectuer après correction
1. ✅ Test de démarrage de l'application
2. ✅ Test de chargement de la page (GET)
3. ✅ Test de la carte interactive
4. ✅ Test de prédiction (POST)
5. ✅ Test de récupération des données API

---

## 📝 Notes complémentaires

### Découverte du bug #4 et #5
Ces bugs nécessitaient une investigation approfondie car ils ne sont pas évidents à première vue. La méthode utilisée :
1. Consultation de la documentation de l'API Rennes Métropole
2. Test de l'endpoint JSON pour voir la structure réelle des données
3. Comparaison avec le code source

### Prévention future
- Utiliser un linter Python (pylint, flake8)
- Mettre en place des tests unitaires
- Valider les clés de dictionnaires avec des données de test
- Utiliser un IDE avec autocomplétion et vérification syntaxique

---

**Document créé le** : 14 avril 2026  
**Projet** : Rennes Traffic Monitoring - Story 4 E5  
**Status** : Bugs identifiés - En attente de correction
