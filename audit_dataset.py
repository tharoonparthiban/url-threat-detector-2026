
import pandas as pd
from urllib.parse import urlsplit, urlunsplit
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("data/urls.csv")
df = df.dropna(subset=["url", "label"]).copy()

# Normalize URLs for duplicate checking
def normalize_url(url):
    try:
        parsed = urlsplit(str(url).strip())
        hostname = (parsed.hostname or "").lower()

        if hostname.startswith("www."):
            hostname = hostname[4:]

        port = parsed.port
        netloc = hostname

        if port and not (
            (parsed.scheme == "http" and port == 80)
            or (parsed.scheme == "https" and port == 443)
        ):
            netloc += f":{port}"

        path = parsed.path.rstrip("/") or "/"

        return urlunsplit((
            parsed.scheme.lower(),
            netloc,
            path,
            parsed.query,
            ""
        ))
    except ValueError:
        return str(url).strip()

df["normalized_url"] = df["url"].apply(normalize_url)

# Exact and normalized duplicates
print("TOTAL ROWS:", len(df))
print("Exact duplicate URLs:", df["url"].duplicated().sum())
print("Normalized duplicate URLs:", df["normalized_url"].duplicated().sum())

# Check whether duplicate URLs have conflicting labels
label_counts = df.groupby("normalized_url")["label"].nunique()
print("Duplicate URLs with conflicting labels:", (label_counts > 1).sum())

# Reproduce the current stratified random split
train_df, test_df = train_test_split(
    df,
    test_size=0.25,
    random_state=42,
    stratify=df["label"]
)

def get_hostname(url):
    try:
        return (urlsplit(str(url)).hostname or "").lower()
    except ValueError:
        return ""

train_hosts = set(train_df["url"].apply(get_hostname))
test_hosts = set(test_df["url"].apply(get_hostname))

shared_hosts = train_hosts.intersection(test_hosts)

print("\nTRAINING HOSTNAMES:", len(train_hosts))
print("TEST HOSTNAMES:", len(test_hosts))
print("HOSTNAMES PRESENT IN BOTH:", len(shared_hosts))
print("HOSTNAME OVERLAP:", round(
    len(shared_hosts) / max(len(test_hosts), 1) * 100, 2
), "%")

print("\nAudit completed.")
