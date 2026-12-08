
import pandas as pd
import matplotlib.pyplot as plt
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
    roc_curve,
    roc_auc_score,
    classification_report
)

# Load original dataset
df = pd.read_csv("data/water_potability.csv")

X = df.drop("Potability", axis=1)
y = df["Potability"]

# Use the same split as model_training.py
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create best model pipeline
best_model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("model", SVC(
        kernel="rbf",
        class_weight="balanced",
        probability=True,
        random_state=42
    ))
])

# Train model
best_model.fit(X_train, y_train)

# Predictions
predictions = best_model.predict(X_test)
probabilities = best_model.predict_proba(X_test)[:, 1]

print("SVM CLASSIFICATION REPORT")
print(classification_report(y_test, predictions))

print("ROC-AUC:", roc_auc_score(y_test, probabilities))

# Create output folders
os.makedirs("outputs/evaluation", exist_ok=True)
os.makedirs("models", exist_ok=True)

# Save trained model
joblib.dump(best_model, "models/best_water_potability_model.pkl")

# Confusion matrix
cm = confusion_matrix(y_test, predictions)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Not Potable", "Potable"]
)

display.plot(cmap="Blues")
plt.title("SVM Confusion Matrix")
plt.tight_layout()
plt.savefig("outputs/evaluation/confusion_matrix.png")
plt.close()

# ROC curve
fpr, tpr, thresholds = roc_curve(y_test, probabilities)
auc = roc_auc_score(y_test, probabilities)

plt.figure(figsize=(7, 5))
plt.plot(fpr, tpr, label=f"SVM (AUC = {auc:.3f})")
plt.plot([0, 1], [0, 1], linestyle="--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("SVM ROC Curve")
plt.legend()
plt.tight_layout()
plt.savefig("outputs/evaluation/roc_curve.png")
plt.close()

print("\nBest model saved successfully!")
print("Evaluation charts saved successfully!")
