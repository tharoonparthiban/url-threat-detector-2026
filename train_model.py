
import pandas as pd

from url_features import extract_features
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    classification_report,
    accuracy_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)
import matplotlib.pyplot as plt
import joblib


# Load dataset
data = pd.read_csv("data/urls.csv")

data = data.dropna(subset=["url", "label"])
data["label"] = data["label"].astype(int)

# Extract URL features
X = data["url"].apply(extract_features)
y = data["label"]

if y.nunique() < 2 or y.value_counts().min() < 2:
    raise ValueError("Need at least two examples of each class.")

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Build ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))
# Generate confusion matrix
cm = confusion_matrix(y_test, predictions)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Legitimate", "Suspicious"]
)

display.plot(cmap="Blues", values_format="d")
plt.title("URL Threat Detector - Confusion Matrix")
plt.tight_layout()

plt.savefig("confusion_matrix.png")
plt.show()

print("Confusion matrix saved successfully!")

# Save model
joblib.dump(model, "url_model.pkl")

print("\nModel saved successfully!")
