# 📝 Todo API

[![CI Status](https://github.com/Teito33/Atelier-final/actions/workflows/ci.yml/badge.svg)](https://github.com/Teito33/Atelier-final/actions/workflows/ci.yml)
![Coverage](https://img.shields.io/badge/Coverage-93%25-success)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

Une API REST simple et robuste pour la gestion de tâches (Todos), construite avec Flask et conçue avec une usine logicielle complète de qualité professionnelle.

---

## 🚀 Fonctionnalités
- Gestion en mémoire des tâches (création, récupération).
- Pipeline CI/CD complet (Lint, Formatter, Tests automatisés avec couverture de 93 %, Sécurité statique Bandit + pip-audit + GitLeaks).
- Prêt pour la conteneurisation Docker et le déploiement sur Google Cloud Run.

---

## 🛠️ Installation locale

### Prérequis
- Python 3.10 ou supérieur

### Étapes

1. **Cloner le projet :**
   ```bash
   git clone https://github.com/Teito33/Atelier-final.git
   cd Atelier-final
   ```

2. **Créer et activer un environnement virtuel :**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # Sur Mac/Linux
   # ou
   .venv\Scripts\activate     # Sur Windows
   ```

3. **Installer les dépendances de développement :**
   ```bash
   pip install -r requirements-dev.txt
   ```

4. **Lancer l'application localement :**
   ```bash
   python src/app.py
   ```
   L'API sera disponible sur [http://localhost:8080](http://localhost:8080).

---

## 🧪 Tests & Qualité de code

### Lancer les tests unitaires avec couverture :
```bash
pytest --cov=src --cov-report=term-missing
```

### Vérifier le formatage et le style du code :
```bash
black --check src/ tests/
ruff check src/ tests/
```

### Lancer les audits de sécurité :
```bash
bandit -r src/
pip-audit -r requirements.txt
```

---

## 🛣️ API Routes

### Accueil
- **URL :** `/`
- **Méthode :** `GET`
- **Réponse :**
  ```json
  {
    "app": "Todo API",
    "status": "ok",
    "version": "1.0.0"
  }
  ```

### Santé de l'API
- **URL :** `/health`
- **Méthode :** `GET`
- **Réponse :**
  ```json
  {
    "status": "healthy"
  }
  ```

### Version de l'application
- **URL :** `/version`
- **Méthode :** `GET`
- **Réponse :**
  ```json
  {
    "version": "1.0.0"
  }
  ```

### Récupérer toutes les tâches
- **URL :** `/tasks`
- **Méthode :** `GET`
- **Réponse :** Listes de toutes les tâches enregistrées.
  ```json
  []
  ```

### Créer une nouvelle tâche
- **URL :** `/tasks`
- **Méthode :** `POST`
- **Corps (JSON) :**
  ```json
  {
    "title": "Faire les courses"
  }
  ```
- **Réponse (201 Created) :**
  ```json
  {
    "id": 1,
    "title": "Faire les courses",
    "done": false
  }
  ```
- **Erreur (400 Bad Request) - si `title` est manquant :**
  ```json
  {
    "error": "title is required"
  }
  ```

---

## 👥 Contribution
Les contributions se font par le biais de Pull Requests soumises à une revue de code obligatoire et au passage réussi du pipeline d'intégration continue (CI). Veuillez consulter `CONTRIBUTING.md` pour plus de détails.

---

## 📄 Licence
Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

---

## 🔍 Recul critique & Pistes d'amélioration

### Limites actuelles de l'application
L'application fournie est volontairement minimaliste pour servir de base d'apprentissage. Cependant, pour un passage en production, plusieurs limites majeures doivent être soulevées :
1. **Stockage volatile en mémoire** : Les tâches sont stockées dans une liste Python globale (`tasks = []`). 
   - **Perte de données** : Tout redémarrage ou plantage du serveur entraîne la suppression complète des tâches.
   - **Incohérence sous Cloud Run (Serverless)** : Cloud Run est conçu pour être *stateless* (sans état) et effectue du scaling automatique (y compris le *scale-to-zero*). Si plusieurs instances du conteneur tournent en parallèle ou redémarrent, chacune aura sa propre liste de tâches isolée en mémoire. Un utilisateur envoyant plusieurs requêtes successives se verra répondre par différentes instances, entraînant une incohérence majeure des données (les tâches apparaissent et disparaissent selon l'instance ciblée).
2. **Absence d'authentification** : Les routes sont entièrement publiques. N'importe qui peut lire, créer ou polluer l'API sans restriction.
3. **Fonctionnalités CRUD incomplètes** : L'API ne permet que la création (`POST`) et la lecture globale (`GET`). Il est impossible de mettre à jour le statut d'une tâche (passer `done` à `true`) ou de la supprimer.
4. **Absence de Rate Limiting** : L'application est vulnérable aux abus ou attaques par déni de service (DoS) par inondation de requêtes POST.

### Pistes d'amélioration proposées
Pour rendre cette API robuste et prête pour la production :
1. **Intégration d'une Base de Données** :
   - *Option Serverless (Free Tier)* : Connexion à **Google Cloud Firestore** ou **MongoDB Atlas** (tiers gratuits généreux) pour persister les données de manière distribuée et partagée entre toutes les instances de conteneurs.
   - *Option SQL* : Utilisation d'une base managée serverless (ex: Neon PostgreSQL avec tier gratuit) ou SQLite en local.
2. **Sécurisation de l'API** :
   - Implémentation d'une authentification basée sur des tokens JWT ou des clés API.
   - Ajout d'un middleware de limitation de débit (Rate Limiting) avec Flask-Limiter.
3. **Complétion du CRUD** :
   - Ajout de la route `PUT /tasks/<int:id>` pour modifier le titre ou l'état d'achèvement.
   - Ajout de la route `DELETE /tasks/<int:id>` pour supprimer une tâche.
4. **Observabilité** :
   - Intégration de logs structurés (JSON format) pour faciliter le débogage sur Google Cloud Logging.
   - Exposition de métriques de performance.

