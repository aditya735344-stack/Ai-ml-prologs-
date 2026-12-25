# Practical 25: Naive Bayes classifier
from sklearn.naive_bayes import GaussianNB

# [study hours, sleep hours]  ->  0 = fail, 1 = pass
X = [[1, 4], [2, 5], [2, 4], [3, 5], [6, 7], [7, 6], [8, 7], [9, 8]]
y = [0, 0, 0, 0, 1, 1, 1, 1]

model = GaussianNB().fit(X, y)
test = [[2, 6], [7, 7]]
for t, pred, prob in zip(test, model.predict(test), model.predict_proba(test)):
    print(t, "->", "Pass" if pred else "Fail", "| probabilities:", prob.round(4))
