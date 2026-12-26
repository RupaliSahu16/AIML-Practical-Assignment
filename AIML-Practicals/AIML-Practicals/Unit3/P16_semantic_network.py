"""Practical 16: Semantic network with forward chaining."""
facts = {("Tweety", "is_a", "Canary"), ("Canary", "is_a", "Bird"),
         ("Bird", "is_a", "Animal"), ("Bird", "can", "Fly"),
         ("Animal", "can", "Breathe")}
original = set(facts)

changed = True
while changed:
    new = set()
    for x, r1, y in facts:
        for a, r2, b in facts:
            if r1 == "is_a" and a == y and r2 in ("is_a", "can"):
                new.add((x, r2, b))
    changed = not new <= facts
    facts |= new

print("Inferred facts:")
for f in sorted(facts - original):
    print(" ", *f)
