# -*- coding: utf-8 -*-
"""机器学习：scikit-learn, torch"""
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import torch

# scikit-learn 示例
iris = load_iris()
X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
clf = RandomForestClassifier()
clf.fit(X_train, y_train)
print("sklearn accuracy:", clf.score(X_test, y_test))

# PyTorch 示例
x = torch.tensor([1.0, 2.0, 3.0])
print("pytorch tensor:", x)