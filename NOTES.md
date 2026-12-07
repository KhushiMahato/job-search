# Notes: what went wrong and what I tried

## Problems I hit
- **venv would not create:** `python3 -m venv` failed because `ensurepip` was missing on Ubuntu. Fixed with `sudo apt install python3.10-venv`.
- **Install took very long:** `pip install sentence-transformers` started downloading about 2 GB of NVIDIA GPU libraries. I cancelled it and installed the CPU-only build of torch first, which is much smaller.
- **Job ids started at 2:** after deleting my first test job, SQLite kept counting up. Fixed by clearing the `sqlite_sequence` row in `seed.py`.
- **New column did not appear:** `CREATE TABLE IF NOT EXISTS` never changes an existing table. I deleted `jobs.db` and recreated it, since `seed.py` can reload the data.

- **Hosting plan changed:** I planned to host on Hugging Face Spaces, but Docker Spaces turned out to need a paid plan, and free static Spaces cannot run Python. Switched to Render's free plan (512 MB RAM).
- **PyTorch too heavy for 512 MB:** I expected `sentence-transformers` with PyTorch not to fit, so I swapped to `fastembed`, which runs the same model through ONNX.

## Experiments
| # | Change | Easy top-1 | Hard top-1 | Notes |
|---|--------|-----------|-----------|-------|
| 0 | Embed title + description | 10/10 | 9/10 | "hire people for the company" returned Sales first instead of HR Recruiter |
| 1 | Repeat title in embedded text | 10/10 | 9/10 | Fixed the hire query, but "protect company systems from hackers" now returns Java Backend first. No net change. |
| 2 | Swap sentence-transformers (PyTorch) for fastembed (ONNX), same MiniLM model | 10/10 | 9/10 | Identical ranks to experiment 1, so no accuracy loss. Done to cut memory for free hosting. |

Test set: 20 queries, 20 jobs, written by me. Too small to prove improvements; one query is 5 points.
