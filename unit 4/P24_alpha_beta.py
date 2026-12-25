# Practical 24: Min-Max vs Alpha-Beta Pruning
tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
count = 0

def minimax(node, is_max):
    global count
    if isinstance(node, int):
        count += 1
        return node
    values = [minimax(child, not is_max) for child in node]
    return max(values) if is_max else min(values)

def alphabeta(node, is_max, alpha=-999, beta=999):
    global count
    if isinstance(node, int):
        count += 1
        return node
    best = -999 if is_max else 999
    for child in node:
        v = alphabeta(child, not is_max, alpha, beta)
        if is_max:
            best = max(best, v)
            alpha = max(alpha, best)
        else:
            best = min(best, v)
            beta = min(beta, best)
        if alpha >= beta:
            break   # prune
    return best

print("Min-Max value:", minimax(tree, True), "| leaves checked:", count)
count = 0
print("Alpha-Beta value:", alphabeta(tree, True), "| leaves checked:", count)
