"""Practical 25: Naive Bayes classifier with scikit-learn."""
from sklearn.naive_bayes import GaussianNB

X = [[2, 50], [3, 55], [1, 40], [7, 85], [8, 90], [6, 80]]   # study hours, attendance
y = [0, 0, 0, 1, 1, 1]                                       # 0 = fail, 1 = pass
model = GaussianNB().fit(X, y)
sample = [[5, 75]]
print("Prediction:", "Pass" if model.predict(sample)[0] else "Fail")
print("Probabilities [fail, pass]:", model.predict_proba(sample).round(4)[0])
