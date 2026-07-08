# Contribuer à Todo API

## Workflow

1. Crée une branche depuis `main`, nommée `feature/description-courte` (ou `fix/description-courte` pour un correctif)
2. Committe tes changements en respectant les [Conventional Commits](https://www.conventionalcommits.org/) :
   - `feat: ...` pour une nouvelle fonctionnalité
   - `fix: ...` pour une correction de bug
   - `docs: ...` pour la documentation
   - `chore: ...` pour la maintenance (config, dépendances...)
   - `test: ...` pour les tests
3. Pousse ta branche et ouvre une Pull Request vers `main`
4. Ta PR doit :
   - passer la CI (lint, tests, sécurité)
   - être approuvée par au moins un·e autre contributeur·rice
5. Une fois approuvée et verte, elle peut être mergée

## Lancer les tests en local

```bash
pip install -r requirements-dev.txt
pytest --cov=src --cov-report=term-missing
