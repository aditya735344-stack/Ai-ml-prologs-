# Practical 28: Bias-Variance tradeoff
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=300, noise=0.35, random_state=1)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

print("depth  train_acc  test_acc")
for depth in [1, 2, 3, 4, 6, 10, 15]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=1).fit(X_train, y_train)
    print(f"{depth:<6} {m.score(X_train, y_train):<10.3f} {m.score(X_test, y_test):.3f}")

print("\nSmall depth = high bias (underfitting)")
print("Large depth = high variance (overfitting: train high, test lower)")
