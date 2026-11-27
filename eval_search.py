from main import search

# (query, id of the job that should appear in the top 3)
TESTS = [
    ("someone who builds APIs in python", 1),
    ("analyse sales numbers with SQL and make dashboards", 2),
    ("train neural networks and deploy models", 3),
    ("design app screens in Figma", 4),
    ("talk to customers and close deals", 5),
    ("build web pages with React", 6),
    ("manage docker and cloud servers", 7),
    ("run social media campaigns", 8),
    ("write reports from client requirements", 9),
    ("build pipelines to move large datasets", 10),
]

hits = 0
for query, expected_id in TESTS:
    results = search(query, k=3)
    ids = [r["id"] for r in results]
    ok = expected_id in ids
    hits += ok
    print("PASS" if ok else "FAIL", "|", query, "|", ids)

print(f"top-3 accuracy: {hits}/{len(TESTS)} = {hits / len(TESTS):.0%}")
