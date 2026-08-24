import re
from datetime import date, timedelta

# Naive rule-based placeholder for the Gemini-based extraction (plan task 6).
# Good enough to demo the confirm/edit flow; not meant to handle real
# phrasing variety -- that's exactly what the LLM step replaces this with.


def extract_job_fields(text: str) -> dict:
    company = None
    at_match = re.search(r"\bat ([A-Z][\w&.'-]*(?:\s+[A-Z][\w&.'-]*)*)", text)
    if at_match:
        company = at_match.group(1).strip().rstrip(".,")

    role = None
    role_match = re.search(r"\b(?:for|as)(?: a| an)? (.+?)(?: at |$)", text, re.IGNORECASE)
    if role_match:
        role = re.sub(r"\s+(role|position)$", "", role_match.group(1).strip(), flags=re.IGNORECASE)

    text_lower = text.lower()
    if "yesterday" in text_lower:
        date_applied = date.today() - timedelta(days=1)
    else:
        date_applied = date.today()

    return {
        "company": company,
        "role": role,
        "date_applied": date_applied,
        "status": "applied",
    }
