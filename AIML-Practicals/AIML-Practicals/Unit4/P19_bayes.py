"""Practical 19: Bayes' theorem for a diagnostic test."""
p_d = 0.01          # prior P(disease)
sens = 0.95         # P(positive | disease)
fpr = 0.05          # P(positive | no disease)

p_pos = sens * p_d + fpr * (1 - p_d)
post_pos = sens * p_d / p_pos
post_neg = (1 - sens) * p_d / (1 - p_pos)
print(f"P(positive) = {p_pos:.4f}")
print(f"P(disease | positive) = {post_pos:.4f}")
print(f"P(disease | negative) = {post_neg:.4f}")
