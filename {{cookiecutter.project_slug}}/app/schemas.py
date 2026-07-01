from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    features: list[float] = Field(..., description="Feature vector for one instance")


class PredictResponse(BaseModel):
    prediction: float
    model_version: str
