# Installation

## Prérequis
- Python 3.10 ou supérieur
- Docker (optionnel, pour la conteneurisation)

## En local

```bash
git clone https://github.com/Teito33/todo-api-convert-buils.git
cd todo-api-convert-buils
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python src/app.py
```

L'API est alors disponible sur `http://localhost:8080`.

## Avec Docker

```bash
docker compose up --build
```
