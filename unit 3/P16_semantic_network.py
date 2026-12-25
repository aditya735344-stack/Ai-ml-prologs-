# Practical 16: Semantic Network + Forward Chaining
network = {
    "canary": {"is_a": "bird", "color": "yellow"},
    "bird": {"is_a": "animal", "has": "wings"},
    "animal": {"can": "breathe"},
}

facts = {(n, rel, val) for n, props in network.items() for rel, val in props.items()}

# rule: a child inherits the properties of its parent
changed = True
while changed:
    changed = False
    for x, r1, y in list(facts):
        if r1 != "is_a":
            continue
        for a, rel, val in list(facts):
            if a == y and (x, rel, val) not in facts:
                facts.add((x, rel, val))
                print("Inferred:", x, rel, val)
                changed = True
