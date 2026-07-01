from fastapi import APIRouter, Depends

from app.auth import require_token
from app.model import MODEL_VERSION, Model, get_model
from app.schemas import PredictRequest, PredictResponse

router = APIRouter()


@router.get("/health", tags=["ops"])
def health() -> dict:
    return {"status": "ok"}


@router.get("/ready", tags=["ops"])
def ready(model: Model = Depends(get_model)) -> dict:
    return {"status": "ready", "model_version": MODEL_VERSION}


@router.post(
    "/predict",
    response_model=PredictResponse,
    tags=["inference"],
    dependencies=[Depends(require_token)],
)
def predict(req: PredictRequest, model: Model = Depends(get_model)) -> PredictResponse:
    return PredictResponse(prediction=model.predict(req.features), model_version=MODEL_VERSION)
