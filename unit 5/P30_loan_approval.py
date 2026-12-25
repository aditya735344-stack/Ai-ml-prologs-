# Practical 30: Rule based Loan Approval with precision, recall, F1
# (income, credit score, actual decision 1=approved)
data = [
    (50000, 750, 1), (20000, 600, 0), (80000, 800, 1), (30000, 720, 1),
    (60000, 580, 0), (25000, 710, 0), (45000, 690, 1), (15000, 500, 0),
    (70000, 710, 1), (40000, 705, 0),
]

def approve(income, score):
    return 1 if income >= 30000 and score >= 700 else 0

pairs = [(actual, approve(i, s)) for i, s, actual in data]
TP = pairs.count((1, 1))
FP = pairs.count((0, 1))
FN = pairs.count((1, 0))

precision = TP / (TP + FP)
recall = TP / (TP + FN)
f1 = 2 * precision * recall / (precision + recall)

print(f"TP={TP} FP={FP} FN={FN}")
print(f"Precision={precision:.2f} Recall={recall:.2f} F1-score={f1:.2f}")
