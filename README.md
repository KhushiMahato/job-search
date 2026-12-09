# Job Search

Describe the job you want in your own words, and the app returns the closest matching jobs. It matches by meaning, not keywords, so "I enjoy writing" finds a Content Writer role.

**Live demo:** https://job-search-wbtb.onrender.com
(Free hosting: the first visit after 15 minutes of inactivity can take up to a minute to load.)

## What it does

- Stores job postings in SQLite, with a vector embedding for each one
- Turns a search phrase into an embedding and ranks jobs by similarity
- Serves a small web page for searching, plus a JSON API
- Includes an evaluation script that measures how often the right job comes back

## How it works

    jobs (title + description)
            |
            v
    embed with all-MiniLM-L6-v2 (fastembed, ONNX)  ---> stored in SQLite as bytes
                                                               |
    search phrase ---> embed ---> dot product with every job --+
                                         |
                                         v
                               top-k jobs, best first ---> JSON ---> web page

1. `seed.py` loads the jobs and stores an embedding next to each one.
2. A search request is embedded with the same model.
3. Vectors are normalized, so the dot product equals cosine similarity.
4. Jobs are sorted by score and the top results are returned.

## Tech stack

Python 3.10, FastAPI, SQLite, fastembed (ONNX runtime), NumPy, plain HTML/CSS/JavaScript, Docker, Render.

## API

- `GET /` : the search page
- `GET /search?q=<text>&k=5` : top-k jobs with similarity scores
- `GET /jobs` : list all jobs
- `POST /jobs` : add a job (title, company, description, location)

## Run it locally

    git clone https://github.com/KhushiMahato/job-search.git
    cd job-search
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python seed.py
    uvicorn main:app --reload

Then open http://127.0.0.1:8000. The first run downloads the embedding model (about 90 MB).

## Evaluation

Run `python eval_search.py`. It uses 20 queries (10 easy, 10 deliberately vague) against 20 jobs, and checks whether a correct job appears in the top 3 and in first place.

| # | Change | Easy top-1 | Hard top-1 | Notes |
|---|--------|-----------|-----------|-------|
| 0 | Embed title + description | 10/10 | 9/10 | "hire people for the company" returned Sales before HR Recruiter |
| 1 | Repeat title in embedded text | 10/10 | 9/10 | Fixed that query but broke "protect company systems from hackers". No net change. |
| 2 | Swap sentence-transformers (PyTorch) for fastembed (ONNX) | 10/10 | 9/10 | Same ranks, so no accuracy loss. Peak memory about 254 MB in a local test. |

Top-3 accuracy is 20/20 in all three runs.

## Limitations

- Only 20 jobs and 20 test queries. One query is worth 5 percentage points, so the results do not prove much yet.
- I wrote the jobs and the queries with help from an AI assistant (Claude), so the test is easier than real user searches.
- Scores are relative. 0.64 does not mean "64% match". Only the ranking is meaningful.
- Search compares against every job. That is fine for thousands of jobs, not millions.
- `POST /jobs` has no authentication, and on the free host the database resets on restart.

## What went wrong along the way

See [NOTES.md](NOTES.md) for the problems I hit and how I fixed them.
