# Practical 14: Elective course recommendation
courses = {
    "Machine Learning": {"ai", "maths", "python"},
    "Web Development": {"web", "design", "javascript"},
    "Cyber Security": {"networking", "security", "linux"},
    "Data Science": {"data", "maths", "python"},
}

def recommend(interests):
    scores = {c: len(tags & interests) for c, tags in courses.items()}
    result = sorted(scores.items(), key=lambda x: -x[1])
    return [(c, s) for c, s in result if s > 0]

text = input("Enter interests/skills (comma separated) [ai,python,maths]: ") or "ai,python,maths"
interests = {w.strip().lower() for w in text.split(",")}

matches = recommend(interests)
if not matches:
    print("No matching elective found")
for course, score in matches:
    print(f"{course} (matched {score})")
