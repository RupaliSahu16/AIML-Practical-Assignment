"""Practical 30: Rule-based loan approval with precision, recall, F1."""
# income (thousands/month), credit score, actual decision
DATA = [(50, 750, 1), (20, 600, 0), (35, 700, 1), (60, 620, 0), (25, 720, 0),
        (45, 680, 1), (80, 800, 1), (15, 550, 0), (32, 660, 1), (28, 710, 1)]

def approve(income, score):
    return int(income >= 30 and score >= 650)

pairs = [(actual, approve(i, s)) for i, s, actual in DATA]
tp, fp, fn = pairs.count((1, 1)), pairs.count((0, 1)), pairs.count((1, 0))
precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)
print(f"Precision={precision:.2f} Recall={recall:.2f} F1={f1:.2f}")
