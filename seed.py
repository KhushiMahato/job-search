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
    ("Data Scientist", "Predictly", "Build predictive models from customer data. Use Python, statistics and machine learning to find patterns.", "Bengaluru"),
    ("Full Stack Developer", "ShipIt", "Work on both React frontends and Node.js backends. Build features end to end.", "Remote"),
    ("QA Engineer", "TestRight", "Write test cases, run automated tests and report bugs before each release.", "Pune"),
    ("AI Research Intern", "DeepMind Labs India", "Read papers, run experiments on language models and help improve model accuracy.", "Hyderabad"),
    ("Product Manager", "LaunchPad", "Decide what to build next. Talk to users, write requirements and work with engineers and designers.", "Gurugram"),
    ("Content Writer", "WordCraft", "Write blog posts, product pages and email newsletters for a growing startup.", "Remote"),
    ("HR Recruiter", "PeopleFirst", "Find candidates, screen resumes, schedule interviews and manage the hiring process.", "Mumbai"),
    ("Customer Support Executive", "HelpDesk Pro", "Answer customer questions by chat and email, solve problems and keep customers happy.", "Ahmedabad"),
    ("Cloud Security Engineer", "SafeNet", "Protect cloud systems from attacks. Review access rules, monitor threats and fix vulnerabilities.", "Delhi"),
    ("Java Backend Developer", "BankTech", "Build secure payment services with Java and Spring Boot and SQL databases.", "Chennai"),
]

init_db()
conn = get_conn()
conn.execute("DELETE FROM jobs")
conn.execute("DELETE FROM sqlite_sequence WHERE name='jobs'")
for title, company, description, location in JOBS:
    vec = embed(f"{title}. {title}. {description}")
    conn.execute(
        "INSERT INTO jobs (title, company, description, location, embedding) VALUES (?, ?, ?, ?, ?)",
        (title, company, description, location, to_blob(vec)),
    )
conn.commit()
conn.close()
print(f"loaded {len(JOBS)} jobs")
