"""Practical 15: FOL resolution with unification.
Prove Mortal(Socrates) from: Man(x) -> Mortal(x), Man(Socrates).
Terms: lowercase strings are variables, capitalised strings are constants."""
from itertools import count

def is_var(t):
    return t[0].islower()

def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t

def unify(a, b):
    if len(a) != len(b):
        return None
    s = {}
    for x, y in zip(a, b):
        x, y = walk(x, s), walk(y, s)
        if x == y:
            continue
        if is_var(x):
            s[x] = y
        elif is_var(y):
            s[y] = x
        else:
            return None
    return s

fresh = count()

def rename(clause):
    n = next(fresh)
    return [(sign, p, tuple(f"{a}_{n}" if is_var(a) else a for a in args))
            for sign, p, args in clause]

def resolve(c1, c2):
    c2 = rename(c2)
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1]:
                s = unify(l1[2], l2[2])
                if s is not None:
                    rest = [l for l in c1 if l != l1] + [l for l in c2 if l != l2]
                    yield frozenset((g, p, tuple(walk(a, s) for a in args))
                                    for g, p, args in rest)

def prove(kb, negated_goal, limit=100):
    clauses = [frozenset(c) for c in kb + [negated_goal]]
    for c1 in clauses:                      # list grows while we loop
        for c2 in list(clauses):
            for r in resolve(list(c1), list(c2)):
                if not r:
                    return True
                if r not in clauses:
                    clauses.append(r)
        if len(clauses) > limit:
            break
    return False

kb = [[(False, "Man", ("x",)), (True, "Mortal", ("x",))],
      [(True, "Man", ("Socrates",))]]
proved = prove(kb, [(False, "Mortal", ("Socrates",))])
print("Mortal(Socrates) is", "PROVED" if proved else "NOT proved")
