
import pandas as pd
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
    roc_curve,
    precision_recall_curve,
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
df = df.drop_duplicates(subset=["url"])


# 3. Normalize URLs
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

# Remove normalized URLs with conflicting labels
label_counts = df.groupby("normalized")["label"].nunique()
conflicts = set(label_counts[label_counts > 1].index)

before = len(df)
df = df[~df["normalized"].isin(conflicts)].copy()

print("Conflicting rows removed:", before - len(df))
print("Remaining URLs:", len(df))
print("Unique hostnames:", df["hostname"].nunique())


# 4. Prepare features and labels
X = df["url"].apply(extract_features)
y = df["label"]
groups = df["hostname"]

if y.nunique() != 2:
    raise ValueError("Dataset must contain both classes.")

# 5. Split by hostname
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
print("Training hostnames:", len(train_hosts))
print("Testing hostnames:", len(test_hosts))
print("Shared hostnames:", len(train_hosts & test_hosts))


# 6. Train experimental model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

print("\nTraining hostname-separated model...")
model.fit(X_train, y_train)


# 7. Predictions and probabilities
predictions = model.predict(X_test)

classes = list(model.classes_)
positive_index = classes.index(1)

probabilities = model.predict_proba(X_test)[:, positive_index]

if y_test.nunique() != 2:
    raise ValueError(
        "Test set must contain both classes for ROC-AUC evaluation."
    )


# 8. Classification metrics
print("\nHOSTNAME-SEPARATED EVALUATION")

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
    labels=[0, 1],
    target_names=["Legitimate", "Suspicious"],
    zero_division=0
))


# 9. Confusion matrix
cm = confusion_matrix(y_test, predictions, labels=[0, 1])

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Legitimate", "Suspicious"]
)

display.plot(cmap="Blues", values_format="d")
plt.title("Hostname-Separated Confusion Matrix")
plt.tight_layout()
plt.savefig("grouped_confusion_matrix.png", dpi=150)
plt.close()

print("\nSaved: grouped_confusion_matrix.png")


# 10. ROC curve
fpr, tpr, thresholds = roc_curve(y_test, probabilities)
roc_auc = roc_auc_score(y_test, probabilities)

plt.figure(figsize=(8, 6))
plt.plot(
    fpr,
    tpr,
    label=f"ROC-AUC = {roc_auc:.4f}"
)
plt.plot([0, 1], [0, 1], linestyle="--", label="Random classifier")

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve - Hostname-Separated Evaluation")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("roc_curve.png", dpi=150)
plt.close()

print("Saved: roc_curve.png")


# 11. Precision-Recall curve
precision, recall, pr_thresholds = precision_recall_curve(
    y_test,
    probabilities
)

avg_precision = average_precision_score(y_test, probabilities)

plt.figure(figsize=(8, 6))
plt.plot(
    recall,
    precision,
    label=f"Average Precision = {avg_precision:.4f}"
)

plt.xlabel("Recall")
plt.ylabel("Precision")
plt.title("Precision-Recall Curve - Hostname-Separated Evaluation")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("precision_recall_curve.png", dpi=150)
plt.close()

print("Saved: precision_recall_curve.png")

print("\nAll evaluation charts generated successfully!")
