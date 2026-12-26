"""Practical 20: Burglary-Alarm Bayesian network."""
from itertools import product

P_B, P_E = 0.001, 0.002
P_A = {(1, 1): 0.95, (1, 0): 0.94, (0, 1): 0.29, (0, 0): 0.001}
P_J = {1: 0.90, 0: 0.05}
P_M = {1: 0.70, 0: 0.01}

def p(prob, value):
    return prob if value else 1 - prob

def joint(b, e, a, j, m):
    return p(P_B, b) * p(P_E, e) * p(P_A[b, e], a) * p(P_J[a], j) * p(P_M[a], m)

print(f"P(J, M, A, not B, not E) = {joint(0, 0, 1, 1, 1):.6f}")
num = sum(joint(1, e, a, 1, 1) for e, a in product((0, 1), repeat=2))
den = sum(joint(b, e, a, 1, 1) for b, e, a in product((0, 1), repeat=3))
print(f"P(Burglary | John and Mary call) = {num / den:.4f}")
