"""
Train, evaluate, save and reload a simple ML model on the Iris dataset.
"""

import os

import joblib
import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split

# Step 1 - Load and explore the dataset
iris = load_iris()
X = iris.data      # features: one row = one flower (4 measurements)
y = iris.target    # target: one value = species of that flower (0, 1, 2)

print("=== Step 1: Dataset exploration ===")
print("Number of samples :", X.shape[0])
print("Number of features:", X.shape[1])
print("Feature names     :", iris.feature_names)
print("Target/class names:", iris.target_names.tolist())
print()

# Step 2 - Create training and test sets (80% / 20%)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
)

print("=== Step 2: Train/test split ===")
print("Training samples:", X_train.shape[0])
print("Test samples    :", X_test.shape[0])
print()

# Step 3 - Choose and train a classifier
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

print("=== Step 3: Model trained (Logistic Regression) ===")
print()

# Step 4 - Make predictions
y_pred = model.predict(X_test)

print("=== Step 4: Predictions (first 10 test samples) ===")
print("Actual   :", [str(iris.target_names[i]) for i in y_test[:10]])
print("Predicted:", [str(iris.target_names[i]) for i in y_pred[:10]])
print()

# Step 5 - Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

correct = int(np.trace(cm))                 # diagonal = correct predictions
incorrect = int(cm.sum() - correct)         # off-diagonal = mistakes

print("=== Step 5: Evaluation ===")
print("Test Accuracy:", accuracy)
print("Confusion Matrix (rows = actual, columns = predicted):")
print(cm)
print("Class order:", iris.target_names.tolist())
print("Correctly classified  :", correct)
print("Incorrectly classified:", incorrect)
print()

# Step 6 - Save the trained model
joblib.dump(model, "model.joblib")

print("=== Step 6: Model saved ===")
print("model.joblib exists:", os.path.exists("model.joblib"))
print()

# Step 7 - Load and reuse the model (no fit() call here!)
loaded_model = joblib.load("model.joblib")
y_pred_loaded = loaded_model.predict(X_test)
loaded_accuracy = accuracy_score(y_test, y_pred_loaded)

print("=== Step 7: Loaded model ===")
print("Original model accuracy:", accuracy)
print("Loaded model accuracy  :", loaded_accuracy)
print("Same accuracy          :", accuracy == loaded_accuracy)
print("Same predictions       :", np.array_equal(y_pred, y_pred_loaded))
