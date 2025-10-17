# FastAPI Feature-Oriented Starter

A minimal, production-leaning FastAPI project scaffold using a **feature/domain-based structure** (inspired by community best practices). Includes:

- Feature folder with `router`, `schemas`, `models`, `service`, `repository`
- Central `APIRouter` composition
- SQLAlchemy 2.0 (sync) + SQLite (easy to switch to Postgres)
- Pydantic v2
- Settings via `pydantic-settings` + `.env`
- Basic tests (pytest)
- Dockerfile

---

## Project Structure

```
fastapi-feature-starter/
├─ app/
│ ├─ main.py
│ ├─ api/
│ │ └─ routes.py
│ ├─ core/
│ │ ├─ config.py
│ │ └─ logging_config.py
│ ├─ db/
│ │ ├─ base.py
│ │ └─ session.py
│ └─ modules/
│   └─ items/
│       ├─ __init__.py
│       ├─ models.py
│       ├─ schemas.py
│       ├─ repository.py
│       ├─ service.py
│       └─ router.py
├─ tests/
│ └─ test_items.py
├─ .env
├─ requirements.txt
└─ Dockerfile
```

---

# Quickstart

python -m venv .venv

## Windows PowerShell

. .venv/Scripts/Activate.ps1

## Install package

pip install -r requirements.txt

## Pick the interpreter

In VS Code, press Ctrl+Shift+P → Python: Select Interpreter → choose your project’s .venv.

## Run project

uvicorn app.main:app --reload

## run tests

pytest -q

## Follow

https://github.com/zhanymkanov/fastapi-best-practices?tab=readme-ov-file#project-structure
https://github.com/Netflix/dispatch
