from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from db import supabase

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
    try:
        resp = supabase.table("jobs").select("id", count="exact").limit(1).execute()
        return {"status": "ok", "job_count": resp.count}
    except Exception as e:
        return {"status": "error", "detail": str(e)}

