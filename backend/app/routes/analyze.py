from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.parser import parse_logs, get_error_messages,get_top_errors
from app.ml.predict import predict_root_cause
from app.llm.gemini_service import explain_log

router = APIRouter(
    prefix="/analyze",
    tags=["Analysis"]
)


@router.post("/")
async def analyze_log(file: UploadFile = File(...)):

    # Read uploaded file
    content = await file.read()
    text = content.decode("utf-8", errors="ignore")

    # Parse log entries
    entries = parse_logs(text)

    # Extract ERROR messages
    errors = get_error_messages(entries)

    if not errors:
        raise HTTPException(
            status_code=400,
            detail="No ERROR logs found."
        )

    # Take first error for MVP
    top_errors = get_top_errors(errors)

    combined_message = "\n".join(
        f"{i+1}. {msg}"
        for i, msg in enumerate(top_errors)
    )

    prediction, confidence = predict_root_cause(top_errors[0])

    analysis = explain_log(
        combined_message,
        prediction
    )

    return {
        "errors": top_errors,
        "confidence": confidence,
        "analysis": analysis
    }