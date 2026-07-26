from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.services.parser import parse_logs
from app.models.log_entry import LogEntry

from app.database.dependency import get_db
from app.models.log import Log
from app.schemas.log import LogCreate
from fastapi import UploadFile, File, HTTPException
import os

router = APIRouter(prefix="/logs", tags=["Logs"])

@router.post("/")
def create_log(log: LogCreate, db: Session = Depends(get_db)):

    new_log = Log(
        filename=log.filename,
        content=log.content,
        status=log.status
    )

    db.add(new_log)
    db.commit()
    db.refresh(new_log)

    return {
        "message": "Log uploaded successfully",
        "id": new_log.id
    }

@router.post("/upload")
async def upload_log(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Allow only specific file types
    allowed_extensions = [".log", ".txt", ".csv"]

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only .log, .txt and .csv files are allowed."
        )

    content = await file.read()
    text = content.decode("utf-8", errors="ignore")

    new_log = Log(
        filename=file.filename,
        content=text,
        status="Uploaded"
    )

    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    
    entries = parse_logs(text)
    print(entries)

    for entry in entries:

        db_entry = LogEntry(
            file_id=new_log.id,
            timestamp=entry["timestamp"],
            level=entry["level"],
            message=entry["message"]
        )

        db.add(db_entry)

    db.commit()

    return {
        "message": "File uploaded successfully",
        "id": new_log.id,
        "filename": file.filename
    }

@router.get("/")
def get_logs(db: Session = Depends(get_db)):
    return db.query(Log).all()