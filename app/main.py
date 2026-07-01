from fastapi import FastAPI

from app.predictor import Predictor
from app.schemas import FeatureData, PredictionResponse

app = FastAPI(title="Movie Recommender API")
predictor = Predictor()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(features: FeatureData):
    result = predictor.predict(features.model_dump(by_alias=True))
    return PredictionResponse(**result)
