# 🛡️ URL Threat Detector

An experimental machine-learning-based cybersecurity application that identifies potentially suspicious URLs using machine learning and rule-based analysis.

## 🚀 Project Overview

URL Threat Detector analyzes website URLs and provides two independent assessments:

- **Machine Learning Detection:** Uses TF-IDF feature extraction and Logistic Regression.
- **Rule-Based Detection:** Checks URL characteristics such as HTTP usage, suspicious keywords, URL length and IP-based hostnames.

The Streamlit dashboard displays ML predictions, suspicious-class probability, rule-based risk scores and security findings.

## ✨ Features

- Machine learning URL classification.
- Rule-based threat analysis.
- Suspicious URL probability display.
- Risk score out of 100.
- Security findings and warning indicators.
- Interactive Streamlit interface.
- Confusion matrix visualization.
- ROC curve and ROC-AUC evaluation.
- Precision-Recall curve and Average Precision.
- Duplicate URL and hostname leakage audits.
- Hostname-separated model evaluation.

## 🧠 Machine Learning Architecture

| Component | Technology |
|---|---|
| Language | Python |
| Data processing | Pandas |
| Feature extraction | TF-IDF Vectorizer |
| ML algorithm | Logistic Regression |
| Model evaluation | Scikit-learn |
| Model storage | Joblib |
| Dashboard | Streamlit |
| Visualization | Matplotlib |

### URL Features

The model uses URL text along with engineered features:

- URL length
- IP address indicator
- Number of dots
- Number of hyphens
- Number of digits

## 📊 Dataset

**Dataset:** PhiUSIIL Phishing URL Dataset  
**Source:** UCI Machine Learning Repository  
**Dataset ID:** 967

- Total URLs downloaded: 235,370
- Legitimate URLs: 134,850
- Suspicious URLs: 100,520

Labels are represented as:

- `0` – Legitimate
- `1` – Suspicious / Phishing

Dataset: https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

License: CC BY 4.0. Retain the original dataset attribution and license information when redistributing it.


## 📈 Model Evaluation

The model was evaluated using a hostname-separated 75/25 train-test split with GroupShuffleSplit.

This prevents URLs from the same hostname appearing in both training and testing sets.

| Metric | Result |
|---|---:|
| Accuracy | 99.27% |
| ROC-AUC | 0.9975 |
| Average Precision | 0.9980 |

### Confusion Matrix

| Actual / Predicted | Legitimate | Suspicious |
|---|---:|---:|
| Legitimate | 33,801 | 8 |
| Suspicious | 425 | 24,724 |

### Evaluation Visualizations

**Confusion Matrix**

![Confusion Matrix](grouped_confusion_matrix.png)

**ROC Curve**

![ROC Curve](roc_curve.png)

**Precision-Recall Curve**

![Precision-Recall Curve](precision_recall_curve.png)

**Validation note:** These results are from a hostname-separated holdout evaluation. They indicate strong performance on this dataset, but do not guarantee equivalent real-world phishing detection performance.

## 🖥️ Application Preview

The Streamlit dashboard displays:

- ML prediction
- Suspicious probability
- Rule