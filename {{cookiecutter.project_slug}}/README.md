# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Run locally

```bash
pip install -e ".[dev]"
export API_TOKEN=dev-token
uvicorn app.main:app --reload --port {{ cookiecutter.port }}
```

| Route | Method | Auth | Purpose |
|-------|--------|------|---------|
| `/health` | GET | no | liveness probe |
| `/ready`  | GET | no | readiness probe (model loaded) |
| `/predict`| POST | Bearer | inference |

## Test

```bash
pytest -q
```

## Docker

```bash
docker build -t {{ cookiecutter.project_slug }} .
docker run -p {{ cookiecutter.port }}:{{ cookiecutter.port }} -e API_TOKEN=dev-token {{ cookiecutter.project_slug }}
```

## Plug in your model

Replace `Model.predict` in `app/model.py` with your artifact (joblib / ONNX /
etc.), loading from `settings.model_path`.
