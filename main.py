from fastapi import FastAPI
from pydantic import BaseModel
from db import init_db, get_conn

app = FastAPI()
init_db()

class Job(BaseModel):
    title: str
    company: str
    description: str
    location: str | None = None

@app.get("/")
def home():
    return {"message": "Job search API is running"}

@app.post("/jobs")
def add_job(job: Job):
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO jobs (title, company, description, location) VALUES (?, ?, ?, ?)",
        (job.title, job.company, job.description, job.location),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return {"id": new_id}
