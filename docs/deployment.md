# Déploiement

L'API est déployée sur **Google Cloud Run**, projet GCP partagé `atelier-final-2026`.

- Image publiée sur Artifact Registry (`todo-repo-convert-buils`)
- Service Cloud Run : `todo-api-convert-buils` (région `europe-west1`)
- Déploiement continu configuré via GitHub Actions (`.github/workflows/cd.yml`), déclenché sur `main`

Voir la section [Déploiement du README](https://github.com/Teito33/todo-api-convert-buils#️-déploiement-cloud-run) pour les commandes détaillées et les limitations connues (WIF).
