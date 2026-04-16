# Livrable Story 4 – Monitorer et débugger l'application Rennes Traffic

## Contexte
Le dépôt d'origine `rennes_traffic_ko` contient des bugs volontaires. L'objectif de la Story 4 est de remettre l'application en état de fonctionnement, d'ajouter un dispositif de monitorage et de journalisation, puis de publier une version débuggée sur GitHub.

## Description des incidents

### Incident 1 – erreurs de syntaxe et d'intégration
L'application Flask initiale ne peut pas fonctionner correctement car plusieurs éléments sont cassés :
- appel de prédiction incohérent ;
- sérialisation Plotly erronée ;
- référence de template incorrecte ;
- fautes de syntaxe dans les utilitaires.

### Incident 2 – erreurs de conception dans la récupération des données
Le code initial suppose des noms de colonnes incohérents par rapport au schéma réel du jeu de données Rennes Métropole. Le dépôt mélange `traffic_status`, `trafficstatus` et `trafficStatus`, ainsi qu'une faute de frappe sur la latitude. Cela empêche une normalisation fiable des données.

### Incident 3 – absence de résilience
Le dépôt ne gère ni panne réseau, ni défaillance de l'API, ni continuité de service. L'application dépend d'un appel réseau fait au chargement global, ce qui rend le démarrage fragile.

## Méthode de résolution
1. Analyse du dépôt source et repérage des anomalies bloquantes.
2. Vérification du schéma du jeu de données Rennes Métropole.
3. Refonte de l'application en FastAPI pour obtenir une architecture plus claire et monitorable.
4. Création d'un service de données robuste avec fallback local.
5. Mise en place de métriques de supervision et d'endpoints d'observabilité.
6. Ajout d'une journalisation d'erreurs horodatée.
7. Ajout d'un test minimal sur la normalisation des données.

## Dispositif de monitorage applicatif
Le monitorage repose sur deux niveaux complémentaires.

### 1. Monitoring HTTP / Prometheus
Le projet utilise `prometheus-fastapi-instrumentator` afin d'exposer les métriques de l'application sur `/metrics`. Cela permet de collecter le nombre de requêtes, leurs durées et leurs statuts HTTP.

### 2. Monitoring métier interne
Un middleware personnalisé suit :
- le nombre total de requêtes ;
- le temps moyen de réponse ;
- le taux d'erreur ;
- le nombre d'erreurs consécutives ;
- le nombre de prédictions ;
- les succès et échecs de rafraîchissement des données.

## Seuils d'alerte
- Temps moyen de réponse supérieur à 2 secondes.
- Taux d'erreur supérieur à 10 %.
- Trois erreurs consécutives.

Ces seuils sont exposés dans les endpoints `/health` et `/stats`.

## Journalisation des erreurs
Le projet utilise le module `logging` de Python avec `RotatingFileHandler`.
Seules les erreurs sont enregistrées dans `logs/errors.log` avec :
- date et heure ;
- niveau ;
- module ;
- message ;
- trace complète.

## Périmètre impacté
Les corrections touchent :
- la récupération des données ;
- la couche de prédiction ;
- l'affichage web ;
- la supervision ;
- la robustesse globale du service.

## Tests réalisés
- test unitaire de normalisation avec schéma de données hétérogène ;
- test fonctionnel prévu sur `/`, `/predict`, `/health`, `/stats` et `/metrics` ;
- test de résilience avec indisponibilité de l'API Rennes et bascule vers les données locales.

## Résultat
L'application est fonctionnelle, monitorée, journalisée et prête à être poussée dans un dépôt GitHub public pour répondre à la Story 4.
