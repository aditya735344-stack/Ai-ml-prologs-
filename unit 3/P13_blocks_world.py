# Practical 13: Blocks World
on = {"A": "B", "B": "C", "C": "table", "D": "table"}

def clear(x):
    return x not in on.values()

def on_table(x):
    return on[x] == "table"

def can_stack(x, y):
    return x != y and clear(x) and clear(y)

def stack(x, y):
    if can_stack(x, y):
        on[x] = y
        print(f"Valid: {x} placed on {y}")
    else:
        print(f"Invalid: cannot place {x} on {y}")

for b in on:
    print(b, "| on:", on[b], "| clear:", clear(b), "| on_table:", on_table(b))

stack("D", "A")   # valid
stack("C", "B")   # invalid, C is not clear
print(on)
