import numpy as np
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from db import init_db, get_conn
from embeddings import embed, to_blob, from_blob

app = FastAPI()
init_db()

class Job(BaseModel):
    title: str
    company: str
    description: str
    location: str | None = None

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/jobs")
def add_job(job: Job):
    vec = embed(f"{job.title}. {job.description}")
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO jobs (title, company, description, location, embedding) VALUES (?, ?, ?, ?, ?)",
        (job.title, job.company, job.description, job.location, to_blob(vec)),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return {"id": new_id}

@app.get("/jobs")
def list_jobs():
    conn = get_conn()
    rows = conn.execute(
        "SELECT id, title, company, location FROM jobs"
    ).fetchall()
    conn.close()
    return [
        {"id": r[0], "title": r[1], "company": r[2], "location": r[3]}
        for r in rows
    ]

@app.get("/search")
def search(q: str, k: int = 5):
    qv = embed(q)
    conn = get_conn()
    rows = conn.execute(
        "SELECT id, title, company, embedding FROM jobs WHERE embedding IS NOT NULL"
    ).fetchall()
    conn.close()
    scored = [(float(np.dot(qv, from_blob(r[3]))), r) for r in rows]
    scored.sort(key=lambda x: x[0], reverse=True)
    return [
        {"id": r[0], "title": r[1], "company": r[2], "score": round(s, 3)}
        for s, r in scored[:k]
    ]
