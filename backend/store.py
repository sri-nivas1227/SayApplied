from datetime import date
from uuid import uuid4

# In-memory placeholder for the Supabase-backed store (plan task 8).
# No persistence across restarts, no per-user scoping yet -- fine for the
# dependency-free demo, not for real use.
_jobs: list[dict] = []


def add_job(job: dict) -> dict:
    record = {**job, "id": str(uuid4())}
    _jobs.append(record)
    return record


def list_jobs(date_from: date | None = None, date_to: date | None = None) -> list[dict]:
    jobs = _jobs
    if date_from:
        jobs = [j for j in jobs if j["date_applied"] >= date_from]
    if date_to:
        jobs = [j for j in jobs if j["date_applied"] <= date_to]
    return sorted(jobs, key=lambda j: j["date_applied"], reverse=True)
