
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from urllib.parse import urlsplit
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    roc_auc_score,
    average_precision_score
)

from url_features import extract_features


# 1. Load and clean dataset
df = pd.read_csv("data/urls.csv")
df = df.dropna(subset=["url", "label"]).copy()
df["label"] = df["label"].astype(int)


# 2. Extract hostname
def get_hostname(url):
    try:
        return (urlsplit(str(url)).hostname or "").lower()
    except ValueError:
        return ""


df["hostname"] = df["url"].apply(get_hostname)
df = df[df["hostname"] != ""].copy()

# Remove exact duplicate URLs
df = df.drop_duplicates(subset=["url"])

# Remove normalized URLs with conflicting labels
def normalize_url(url):
    try:
        parsed = urlsplit(str(url).strip())
        hostname = (parsed.hostname or "").lower()

        if hostname.startswith("www."):
            hostname = hostname[4:]

        path = parsed.path.rstrip("/") or "/"

        return (
            parsed.scheme.lower(),
            hostname,
            path,
            parsed.query
        )
    except ValueError:
        return None


df["normalized"] = df["url"].apply(normalize_url)

label_counts = df.groupby("normalized")["label"].nunique()
conflicts = set(label_counts[label_counts > 1].index)

before = len(df)
df = df[~df["normalized"].isin(conflicts)].copy()

print("Conflicting rows removed:", before - len(df))
print("Remaining URLs:", len(df))
print("Unique hostnames:", df["hostname"].nunique())


# 3. Prepare features and labels
X = df["url"].apply(extract_features)
y = df["label"]
groups = df["hostname"]

if y.nunique() < 2:
    raise ValueError("Dataset must contain both classes.")


# 4. Split by hostname
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.25,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=groups)
)

X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]

y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

train_hosts = set(groups.iloc[train_idx])
test_hosts = set(groups.iloc[test_idx])

assert train_hosts.isdisjoint(test_hosts)

print("\nTraining URLs:", len(X_train))
print("Testing URLs:", len(X_test))
print("Shared hostnames:", len(train_hosts & test_hosts))


# 5. Build and train model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

print("\nTraining hostname-separated model...")
model.fit(X_train, y_train)


# 6. Evaluate model
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]

print("\nHOSTNAME-SEPARATED MODEL RESULTS")

print("Accuracy:", round(
    accuracy_score(y_test, predictions), 4
))

print("ROC-AUC:", round(
    roc_auc_score(y_test, probabilities), 4
))

print("Average Precision:", round(
    average_precision_score(y_test, probabilities), 4
))

print("\nClassification Report:")

print(classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Suspicious"],
    zero_division=0
))


# 7. Generate confusion matrix
cm = confusion_matrix(y_test, predictions, labels=[0, 1])

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Legitimate", "Suspicious"]
)

display.plot(cmap="Blues", values_format="d")
plt.title("Hostname-Separated URL Detection")
plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=150)
plt.close()

print("\nConfusion matrix saved.")


# 8. Save trained model
joblib.dump(model, "url_model.pkl")

print("\nHostname-separated model saved successfully!")
