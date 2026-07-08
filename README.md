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
