# Practical 27: Exam performance prediction
from sklearn.tree import DecisionTreeClassifier

# [attendance %, internal marks out of 30]
X = [[90, 27], [85, 22], [75, 20], [80, 18], [60, 10], [50, 15], [40, 8], [70, 9]]
y = ["Pass", "Pass", "Pass", "Pass", "Fail", "Fail", "Fail", "Fail"]

model = DecisionTreeClassifier(random_state=0).fit(X, y)

att = float(input("Attendance % [78]: ") or 78)
marks = float(input("Internal marks out of 30 [19]: ") or 19)
print("Predicted result:", model.predict([[att, marks]])[0])
