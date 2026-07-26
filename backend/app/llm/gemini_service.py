import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-2.5-flash-lite"


def explain_log(log_message: str, root_cause: str):

    prompt = f"""
You are a Senior Site Reliability Engineer.

Log Message:
{log_message}

Predicted Root Cause:
{root_cause}

Return ONLY valid JSON.

Structure:

{{
    "root_cause":"...",
    "explanation":"...",
    "solutions":[
        "...",
        "..."
    ],
    "prevention":[
        "...",
        "..."
    ]
}}

Do not use markdown.
Do not use ```json.
Do not write anything except JSON.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    text = response.text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    try:
        return json.loads(text)

    except Exception:

        return {
            "root_cause": root_cause,
            "explanation": text,
            "solutions": [],
            "prevention": []
        }