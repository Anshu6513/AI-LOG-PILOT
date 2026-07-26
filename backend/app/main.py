from fastapi import FastAPI

from app.database.connection import engine
from app.database.base import Base

from app.models.log import Log
from app.models.log_entry import LogEntry
from app.routes.logs import router as log_router

from app.routes.predict import router as predict_router
from app.routes.analyze import router as analyze_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="LogPilot AI")

app.include_router(log_router)
app.include_router(predict_router)
app.include_router(analyze_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to LogPilot AI Backend"
    }