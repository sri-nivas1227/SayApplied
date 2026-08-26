import json
from datetime import date

import google.generativeai as genai

from config import settings

MODEL_NAME = "gemini-3.6-flash"

if settings.gemini_api_key:
    genai.configure(api_key=settings.gemini_api_key)

_model = genai.GenerativeModel(MODEL_NAME) if settings.gemini_api_key else None

_PROMPT_TEMPLATE = """Extract job application details from the sentence below and \
return JSON with exactly these fields: company (string), role (string), \
date_applied (YYYY-MM-DD), status (one of: applied, interview, offer, rejected; \
default "applied" if not mentioned).

Resolve relative dates ("today", "yesterday", weekday names) using today's date: {today}.

Sentence: "{text}"
"""


def extract_job_fields(text: str) -> dict:
    if _model is None:
        raise RuntimeError("GEMINI_API_KEY is not configured")

    prompt = _PROMPT_TEMPLATE.format(today=date.today().isoformat(), text=text)
    response = _model.generate_content(
        prompt,
        generation_config={"response_mime_type": "application/json"},
    )
    data = json.loads(response.text)

    return {
        "company": data.get("company"),
        "role": data.get("role"),
        "date_applied": data.get("date_applied") or date.today().isoformat(),
        "status": data.get("status") or "applied",
    }
