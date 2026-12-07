from main import search

# (query, set of job ids that count as a correct answer in the top 3)
EASY = [
    ("someone who builds APIs in python", {1}),
    ("analyse sales numbers with SQL and make dashboards", {2}),
    ("train neural networks and deploy models", {3}),
    ("design app screens in Figma", {4}),
    ("talk to customers and close deals", {5}),
    ("build web pages with React", {6}),
    ("manage docker and cloud servers", {7}),
    ("run social media campaigns", {8}),
    ("write reports from client requirements", {9}),
    ("build pipelines to move large datasets", {10}),
]

HARD = [
    ("I like working with numbers", {2, 9, 11}),
    ("fresher role in AI", {3, 11, 14}),
    ("someone to test software before release", {13}),
    ("protect company systems from hackers", {19}),
    ("I enjoy writing", {16}),
    ("hire people for the company", {17}),
    ("help unhappy customers", {18}),
    ("build payment services in Java", {20}),
    ("decide what product features to build", {15}),
    ("build full websites, frontend and backend", {6, 12}),
]

def run(name, tests):
    hits = 0
    top1 = 0
    for query, good_ids in tests:
        ids = [r["id"] for r in search(query, k=3)]
        ok = any(i in good_ids for i in ids)
        hits += ok
        top1 += ids[0] in good_ids
        print("PASS" if ok else "FAIL", "|", query, "|", ids)
    print(f"{name}: top-3 {hits}/{len(tests)} = {hits / len(tests):.0%}, top-1 {top1}/{len(tests)} = {top1 / len(tests):.0%}\n")
    return hits

total = run("easy", EASY) + run("hard", HARD)
n = len(EASY) + len(HARD)
print(f"overall top-3 accuracy: {total}/{n} = {total / n:.0%}")
