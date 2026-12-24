
import pandas as pd
import re
import ipaddress

from urllib.parse import urlparse
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
import joblib


def extract_features(url):
    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    return " ".join([
        url.lower(),
        f"length_{len(url)}",
        f"ip_{has_ip}",
        f"dots_{url.count('.')}",
        f"hyphens_{url.count('-')}",
        f"digits_{sum(c.isdigit() for c in url)}"
    ])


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

# Save model
joblib.dump(model, "url_model.pkl")

print("\nModel saved successfully!")
