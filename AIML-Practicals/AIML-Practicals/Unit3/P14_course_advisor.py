"""Practical 14: Elective recommendation."""
COURSES = {
    "Machine Learning": {"ai", "maths", "python"},
    "Web Development": {"web", "design", "javascript"},
    "Cyber Security": {"security", "networks"},
    "Data Analytics": {"data", "maths", "statistics"},
}

def recommend(interests):
    scores = {c: len(tags & interests) for c, tags in COURSES.items()}
    return sorted((c for c in scores if scores[c]), key=lambda c: -scores[c])

text = input("Enter interests/skills (comma separated): ")
result = recommend({w.strip().lower() for w in text.split(",")})
print("Recommended:", ", ".join(result) if result else "No match found")
