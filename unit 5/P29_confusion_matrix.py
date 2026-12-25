# Practical 29: Accuracy from confusion matrix
actual    = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]
predicted = [1, 0, 0, 1, 0, 1, 1, 0, 1, 0]
pairs = list(zip(actual, predicted))

TP = pairs.count((1, 1))
TN = pairs.count((0, 0))
FP = pairs.count((0, 1))
FN = pairs.count((1, 0))

print(f"TP={TP} TN={TN} FP={FP} FN={FN}")
print(f"Accuracy = {(TP + TN) / len(pairs) * 100:.2f}%")
