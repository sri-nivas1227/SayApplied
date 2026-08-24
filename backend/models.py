from datetime import date

from pydantic import BaseModel


class ExtractRequest(BaseModel):
    text: str


class ExtractResponse(BaseModel):
    company: str | None
    role: str | None
    date_applied: date
    status: str


class JobCreate(BaseModel):
    company: str
    role: str
    date_applied: date
    status: str = "applied"
    source: str | None = None
    notes: str | None = None


class Job(JobCreate):
    id: str
