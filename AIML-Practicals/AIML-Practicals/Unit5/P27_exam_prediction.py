"""Practical 27: Exam outcome prediction (decision tree)."""
from sklearn.tree import DecisionTreeClassifier

# attendance %, internal marks (out of 30)
X = [[90, 27], [80, 22], [75, 18], [85, 25], [50, 10], [60, 8], [40, 15], [65, 9]]
y = ["Pass", "Pass", "Pass", "Pass", "Fail", "Fail", "Fail", "Fail"]
model = DecisionTreeClassifier(random_state=0).fit(X, y)
for student in [[82, 20], [45, 9]]:
    print(f"attendance={student[0]}, internal={student[1]} -> {model.predict([student])[0]}")
