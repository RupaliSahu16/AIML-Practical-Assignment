"""Practical 22: Weather prediction from humidity and temperature (Naive Bayes)."""
DATA = [("high", "low", "rain"), ("high", "mild", "rain"), ("high", "low", "rain"),
        ("normal", "mild", "sunny"), ("normal", "high", "sunny"),
        ("normal", "high", "sunny"), ("high", "high", "sunny"),
        ("normal", "low", "rain")]

def predict(humidity, temp):
    scores = {}
    for label in ("rain", "sunny"):
        rows = [r for r in DATA if r[2] == label]
        p_h = (sum(r[0] == humidity for r in rows) + 1) / (len(rows) + 2)
        p_t = (sum(r[1] == temp for r in rows) + 1) / (len(rows) + 3)
        scores[label] = len(rows) / len(DATA) * p_h * p_t
    total = sum(scores.values())
    return {k: v / total for k, v in scores.items()}

for h, t in [("high", "low"), ("normal", "high")]:
    probs = predict(h, t)
    best = max(probs, key=probs.get)
    print(f"humidity={h}, temp={t} -> {best} ({probs[best]:.2%})")
