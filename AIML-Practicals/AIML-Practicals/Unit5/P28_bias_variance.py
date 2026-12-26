"""Practical 28: Bias-Variance tradeoff with decision tree depth."""
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=400, noise=0.3, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

print("Depth  Train  Test")
for depth in [1, 3, 5, 8, None]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)
    print(f"{str(depth):5}  {m.score(X_train, y_train):.3f}  {m.score(X_test, y_test):.3f}")
print("Low depth underfits (high bias); unlimited depth overfits (high variance).")
