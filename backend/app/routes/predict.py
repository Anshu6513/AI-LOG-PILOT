from fastapi import APIRouter
from pydantic import BaseModel

from app.ml.predict import predict_root_cause
from app.llm.gemini_service import explain_log

router = APIRouter(prefix="/predict", tags=["Prediction"])


class PredictRequest(BaseModel):
    message: str


@router.post("/")
def predict(data: PredictRequest):

    prediction, confidence = predict_root_cause(data.message)

    explanation = explain_log(
        data.message,
        prediction
    )

    return {
        "root_cause": prediction,
        "confidence": confidence,
        "analysis": explanation
    }