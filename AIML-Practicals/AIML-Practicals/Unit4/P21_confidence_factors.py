"""Practical 21: MYCIN-style certainty factors (positive evidence)."""
RULES = [
    ({"fever", "cough"}, "flu", 0.7),
    ({"body_ache"}, "flu", 0.4),
    ({"sneezing"}, "cold", 0.6),
]
evidence = {"fever": 0.9, "cough": 0.8, "body_ache": 0.6, "sneezing": 0.3}

result = {}
for conditions, outcome, rule_cf in RULES:
    if conditions <= evidence.keys():
        cf = min(evidence[c] for c in conditions) * rule_cf
        old = result.get(outcome, 0)
        result[outcome] = old + cf * (1 - old)

for outcome, cf in result.items():
    print(f"{outcome}: confidence {cf:.3f}")
