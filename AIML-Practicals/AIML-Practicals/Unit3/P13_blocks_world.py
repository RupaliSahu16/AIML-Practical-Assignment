"""Practical 13: Blocks World state validity (on, clear, on_table)."""

def is_valid(on, on_table, clear):
    blocks = set(on) | set(on.values()) | on_table
    supports = list(on.values())
    if set(on) & on_table:                      # cannot be in two places
        return False
    if len(supports) != len(set(supports)):     # one block directly on another
        return False
    if clear != blocks - set(supports):
        return False
    for b in blocks:                            # every stack must reach the table
        seen = set()
        while b in on:
            if b in seen:
                return False
            seen.add(b)
            b = on[b]
        if b not in on_table:
            return False
    return True

print("State 1:", is_valid({"A": "B", "B": "C"}, {"C"}, {"A"}))
print("State 2:", is_valid({"A": "B", "B": "A"}, set(), set()))
print("State 3:", is_valid({"A": "C", "B": "C"}, {"C"}, {"A", "B"}))
