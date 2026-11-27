from db import init_db, get_conn
from embeddings import embed, to_blob

JOBS = [
    ("Python Backend Developer", "Acme Tech", "Build REST APIs with FastAPI and SQL. Work with Python, databases and cloud deployment.", "Bengaluru"),
    ("Data Analyst", "Insight Labs", "Analyse sales data with SQL and Excel. Build dashboards and report trends to managers.", "Ahmedabad"),
    ("Machine Learning Engineer", "Neural Works", "Train and deploy machine learning models. Use Python, PyTorch and embeddings for search.", "Gurugram"),
    ("UI/UX Designer", "Pixel Studio", "Design mobile app screens in Figma. Run user research and improve usability.", "Mumbai"),
    ("Sales Executive", "GrowFast", "Reach out to new customers, run product demos and close deals. Strong communication needed.", "Delhi"),
    ("Frontend Developer", "Webify", "Build responsive web pages with React and JavaScript. Work closely with designers.", "Pune"),
    ("DevOps Engineer", "CloudNine", "Manage Docker containers, CI/CD pipelines and cloud servers on AWS.", "Hyderabad"),
    ("Digital Marketing Intern", "BrandBuzz", "Plan social media campaigns, write content and track engagement numbers.", "Remote"),
    ("Business Analyst", "FinEdge", "Gather requirements from clients, write reports and analyse business processes.", "Mumbai"),
    ("Data Engineer", "StreamData", "Build data pipelines with Python and SQL. Move and clean large datasets.", "Bengaluru"),
]

init_db()
conn = get_conn()
conn.execute("DELETE FROM jobs")
conn.execute("DELETE FROM sqlite_sequence WHERE name='jobs'")
for title, company, description, location in JOBS:
    vec = embed(f"{title}. {description}")
    conn.execute(
        "INSERT INTO jobs (title, company, description, location, embedding) VALUES (?, ?, ?, ?, ?)",
        (title, company, description, location, to_blob(vec)),
    )
conn.commit()
conn.close()
print(f"loaded {len(JOBS)} jobs")
