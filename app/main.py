from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.model import load_model

app = FastAPI(title="inference-gateway")


class PredictRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)


class PredictResponse(BaseModel):
    label: str
    score: float
    model_version: str


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/models/sentiment/predict")
def predict(body: PredictRequest) -> PredictResponse:
    model = load_model()
    label, score = model.predict(body.text)
    return PredictResponse(label=label, score=score, model_version=model.version)
