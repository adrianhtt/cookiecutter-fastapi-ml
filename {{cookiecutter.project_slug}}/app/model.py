"""Pluggable model loader.

Replace ``Model.predict`` with your real artifact (joblib / pickle / ONNX / ...).
The default is a deterministic stub so the service runs end-to-end out of the box.
"""
from __future__ import annotations

from app.config import settings  # noqa: F401  (use settings.model_path when loading)

MODEL_VERSION = "0.1.0-stub"


class Model:
    def __init__(self) -> None:
        # e.g. self._model = joblib.load(settings.model_path)
        self._loaded = True

    def predict(self, features: list[float]) -> float:
        # Replace with: self._model.predict([features])[0]
        return float(sum(features) / len(features)) if features else 0.0


_model: Model | None = None


def get_model() -> Model:
    global _model
    if _model is None:
        _model = Model()
    return _model
