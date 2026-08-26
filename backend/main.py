from datetime import date

from fastapi import FastAPI, File, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware

import store as job_store
from db import supabase
from extraction import extract_job_fields
from models import ExtractRequest, ExtractResponse, Job, JobCreate
from transcription import transcribe_audio

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"message": "Job Tracking Agent Server is Healthy"}


@app.get("/db-health")
def db_health():
    if supabase is None:
        return {"status": "not_configured"}
    try:
        resp = supabase.table("jobs").select("id", count="exact").limit(1).execute()
        return {"status": "ok", "job_count": resp.count}
    except Exception as e:
        return {"status": "error", "detail": str(e)}


@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    audio_bytes = await file.read()
    text = transcribe_audio(audio_bytes, file.filename or "audio.webm")
    return {"text": text}


@app.post("/extract", response_model=ExtractResponse)
def extract(payload: ExtractRequest):
    return extract_job_fields(payload.text)


@app.post("/jobs", response_model=Job)
def create_job(payload: JobCreate):
    return job_store.add_job(payload.model_dump())


@app.get("/jobs", response_model=list[Job])
def get_jobs(date_from: date | None = Query(None), date_to: date | None = Query(None)):
    return job_store.list_jobs(date_from, date_to)

