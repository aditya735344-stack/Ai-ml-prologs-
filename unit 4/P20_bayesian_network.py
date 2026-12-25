# Practical 20: Burglary-Alarm Bayesian Network (probability tables)
from itertools import product

P_B, P_E = 0.001, 0.002
P_A = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}

def pr(p, value):
    return p if value else 1 - p

def joint(b, e, a, j, m):
    return pr(P_B, b) * pr(P_E, e) * pr(P_A[(b, e)], a) * pr(P_J[a], j) * pr(P_M[a], m)

# joint probability: John and Mary call, alarm rings, no burglary, no earthquake
print(f"P(j, m, a, ~b, ~e) = {joint(False, False, True, True, True):.6f}")

# posterior: P(Burglary | John calls, Mary calls)
num = {True: 0.0, False: 0.0}
for b, e, a in product([True, False], repeat=3):
    num[b] += joint(b, e, a, True, True)
print(f"P(Burglary | j, m) = {num[True] / (num[True] + num[False]):.4f}")
