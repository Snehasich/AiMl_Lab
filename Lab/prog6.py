import numpy as np
from sklearn import tree
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

data = load_breast_cancer()
x = data.data
y = data.target

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42)

clf = DecisionTreeClassifier(random_state=42)

clf.fit(x_train, y_train)

y_pred = clf.predict(x_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy of Decision Tree classifier : {accuracy * 100:.2f}%")

new_sample = np.array([[14.3, 18.1, 92.8, 600.1, 0.097, 0.084, 0.083, 0.080, 0.077, 0.064, 0.087, 0.087, 0.077, 0.089, 0.085, 0.085, 0.080, 0.095, 0.087, 0.090, 0.091, 0.080, 0.076, 0.080, 0.092, 0.079, 0.089, 0.090, 0.091, 0.089]])

new_prediction = clf.predict(new_sample)

print(f"Predicted class for the new sample : {'Begin' if new_prediction[0] == 1 else 'Malignant'}")

import matplotlib.pyplot as plt
plt.figure(figsize=(12,8))
tree.plot_tree(clf, filled=True, feature_names=data.feature_names, class_names=data.target_names)
plt.show()
