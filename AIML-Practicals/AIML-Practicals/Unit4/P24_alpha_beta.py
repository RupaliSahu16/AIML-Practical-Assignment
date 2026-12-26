"""Practical 24: Alpha-Beta pruning vs plain Min-Max."""
TREE = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]

def minimax(node, is_max, seen):
    if isinstance(node, int):
        seen.append(node)
        return node
    values = [minimax(c, not is_max, seen) for c in node]
    return max(values) if is_max else min(values)

def alphabeta(node, is_max, a, b, seen):
    if isinstance(node, int):
        seen.append(node)
        return node
    best = float("-inf") if is_max else float("inf")
    for child in node:
        v = alphabeta(child, not is_max, a, b, seen)
        if is_max:
            best, a = max(best, v), max(a, v)
        else:
            best, b = min(best, v), min(b, v)
        if a >= b:
            break
    return best

m, ab = [], []
print("Min-Max value:", minimax(TREE, True, m), "| leaves checked:", len(m))
print("Alpha-Beta value:", alphabeta(TREE, True, float("-inf"), float("inf"), ab),
      "| leaves checked:", len(ab))
