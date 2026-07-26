from pathlib import Path
import joblib

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "model.pkl")
vectorizer = joblib.load(BASE_DIR / "vectorizer.pkl")


def predict_root_cause(message: str):
    vec = vectorizer.transform([message])
    prediction = model.predict(vec)[0]

    # Confidence score
    probabilities = model.predict_proba(vec)[0]
    confidence = max(probabilities)

    return prediction, round(float(confidence), 3)