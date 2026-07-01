# cookiecutter-fastapi-ml

A [Cookiecutter](https://cookiecutter.readthedocs.io) template for **production ML
model-serving APIs** with FastAPI. Generate a service that has typed config,
bearer-token auth, liveness/readiness probes, a pluggable model loader, a
non-root Dockerfile, a Helm chart with safe placeholder values, GitHub Actions
CI, and a test suite.

## Usage

```bash
pip install cookiecutter
cookiecutter gh:adrianhtt/cookiecutter-fastapi-ml
```

Then run the generated service:

```bash
cd ml-service
pip install -e ".[dev]"
export API_TOKEN=dev-token
uvicorn app.main:app --reload
pytest
```

## What you get

- **FastAPI** app factory with structured logging
- **Typed settings** via `pydantic-settings` (env / `.env`)
- **Bearer-token auth** dependency on protected routes
- `/health` (liveness) and `/ready` (readiness) endpoints
- **Pluggable model loader** (`app/model.py`) — drop in your artifact
- **Dockerfile** (slim, non-root) and a **Helm chart** with generic placeholders
- **GitHub Actions** CI (ruff + pytest)

MIT licensed. Built by Adrian Hartanto as a clean-room reference template.
