# Practical 15: Resolution + Unification in First Order Logic
# Literal: (sign, predicate, argument). Variables start with '?'
# KB: Man(x) -> Mortal(x),  Man(Socrates).   Prove: Mortal(Socrates)

def unify(a, b):
    if a == b:
        return {}
    if a.startswith("?"):
        return {a: b}
    if b.startswith("?"):
        return {b: a}
    return None

def substitute(clause, s):
    return frozenset((sign, p, s.get(arg, arg)) for sign, p, arg in clause)

def resolve(c1, c2):
    results = []
    for l1 in c1:
        for l2 in c2:
            if l1[1] == l2[1] and l1[0] != l2[0]:
                s = unify(l1[2], l2[2])
                if s is not None:
                    new = substitute((c1 - {l1}) | (c2 - {l2}), s)
                    results.append(new)
    return results

def prove(kb, goal):
    negated = frozenset([(not goal[0], goal[1], goal[2])])
    clauses = set(kb) | {negated}
    while True:
        new = set()
        for c1 in clauses:
            for c2 in clauses:
                for r in resolve(c1, c2):
                    print(set(c1), "+", set(c2), "->", set(r) if r else "EMPTY")
                    if not r:
                        return True
                    new.add(r)
        if new <= clauses:
            return False
        clauses |= new

kb = [
    frozenset([(False, "Man", "?x"), (True, "Mortal", "?x")]),
    frozenset([(True, "Man", "Socrates")]),
]
ok = prove(kb, (True, "Mortal", "Socrates"))
print("Theorem proved: Socrates is mortal" if ok else "Cannot prove")
