
import pandas as pd
import shutil
from pathlib import Path
from ucimlrepo import fetch_ucirepo

# Project paths
data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

output_file = data_dir / "urls.csv"
backup_file = data_dir / "urls_small_backup.csv"

# Preserve the original small dataset
if output_file.exists() and not backup_file.exists():
    shutil.copy2(output_file, backup_file)
    print("Original dataset backed up.")

print("Downloading UCI PhiUSIIL dataset...")

# Fetch dataset
dataset = fetch_ucirepo(id=967)

X = dataset.data.features
y = dataset.data.targets

# Extract URL and original labels
df = pd.DataFrame({
    "url": X["URL"],
    "original_label": y["label"]
})

# Remove missing values and duplicates
df = df.dropna(subset=["url", "original_label"])
df = df.drop_duplicates(subset=["url"])

# Convert labels:
# Original 1 = legitimate -> 0
# Original 0 = phishing -> 1
df["label"] = 1 - df["original_label"].astype(int)

# Keep only the columns needed by our model
df = df[["url", "label"]]

# Save prepared dataset
df.to_csv(output_file, index=False)

print("\nDataset prepared successfully!")
print("Total URLs:", len(df))
print("\nClass distribution:")
print("Legitimate:", (df["label"] == 0).sum())
print("Suspicious:", (df["label"] == 1).sum())
print("\nSaved to:", output_file)
