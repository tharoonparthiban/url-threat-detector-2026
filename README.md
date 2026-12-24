# \# 🛡️ URL Threat Detector

# 

# An experimental machine-learning-based cybersecurity application that identifies potentially suspicious URLs using machine learning and rule-based analysis.

# 

# \## 🚀 Project Overview

# 

# URL Threat Detector analyzes website URLs and provides two independent assessments:

# 

# \- \*\*Machine Learning Detection:\*\* Uses TF-IDF feature extraction and Logistic Regression to classify URLs.

# \- \*\*Rule-Based Detection:\*\* Checks URL characteristics such as HTTP usage, suspicious keywords, URL length and IP-based hostnames.

# 

# The application provides a Streamlit dashboard with prediction results, suspicious-class probability, risk scores and security findings.

# 

# \## ✨ Features

# 

# \- Machine learning URL classification.

# \- Rule-based threat analysis.

# \- Suspicious URL probability display.

# \- Risk score out of 100.

# \- Security findings and warning indicators.

# \- Interactive Streamlit interface.

# \- Model evaluation with classification report and confusion matrix.

# 

# \## 🧠 Machine Learning Architecture

# 

# | Component | Technology |

# |---|---|

# | Language | Python |

# | Data processing | Pandas |

# | Feature extraction | TF-IDF Vectorizer |

# | ML algorithm | Logistic Regression |

# | Model evaluation | Scikit-learn |

# | Model storage | Joblib |

# | Dashboard | Streamlit |

# | Visualization | Matplotlib |

# 

# \### URL Features

# 

# The model uses URL text and additional engineered features:

# 

# \- URL length

# \- IP address indicator

# \- Number of dots

# \- Number of hyphens

# \- Number of digits

# 

# \## 📊 Dataset

# 

# \*\*Dataset:\*\* PhiUSIIL Phishing URL Dataset  

# \*\*Source:\*\* UCI Machine Learning Repository  

# \*\*Dataset ID:\*\* 967

# 

# \- Total unique URLs after cleaning: 235,370

# \- Legitimate URLs: 134,850

# \- Phishing URLs: 100,520

# 

# Original labels were converted to:

# \- `0` – Legitimate

# \- `1` – Suspicious / Phishing

# 

# Dataset source: https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

# 

# License: CC BY 4.0. Please retain the dataset's original attribution and license information when redistributing it.

# 

# \## 📈 Model Evaluation

# 

# The model was evaluated using a stratified 75/25 train-test split.

# 

# | Metric | Result |

# |---|---:|

# | Accuracy | 99.31% |

# | Suspicious Precision | 99.99% |

# | Suspicious Recall | 98.39% |

# | Suspicious F1-score | 99.18% |

# 

# \### Confusion Matrix

# 

# | Actual / Predicted | Legitimate | Suspicious |

# |---|---:|---:|

# | Legitimate | 33,710 | 3 |

# | Suspicious | 405 | 24,725 |

# 

# !\[Confusion Matrix](confusion\_matrix.png)

# 

# \*Note: These results are from a random held-out split of the dataset. Independent testing and duplicate-leakage checks are still required before claiming real-world performance.\*

# 

# \## 🖥️ Application Preview

# 

# The Streamlit dashboard displays:

# \- ML prediction

# \- Suspicious probability

# \- Rule-based risk score

# \- Detection category

# \- Security findings

# 

# \## ⚙️ Installation and Setup

# 

# \### 1. Clone the repository

# 

# ```bash

# git clone https://github.com/tharoonparthiban/url-threat-detector-2026.git

# cd url-threat-detector-2026

# ```

# 

# \### 2. Create a virtual environment

# 

# ```bash

# python -m venv venv

# ```

# 

# \### 3. Activate the environment

# 

# Windows:

# 

# ```bash

# venv\\Scripts\\activate

# ```

# 

# \### 4. Install dependencies

# 

# ```bash

# pip install -r requirements.txt

# pip install ucimlrepo

# ```

# 

# \### 5. Download the dataset

# 

# ```bash

# python download\_dataset.py

# ```

# 

# \### 6. Train the model

# 

# ```bash

# python train\_model.py

# ```

# 

# \### 7. Run the application

# 

# ```bash

# streamlit run app.py

# ```

# 

# Open `http://localhost:8501` in your browser.

# 

# \## 📁 Project Structure

# 

# ```text

# url-threat-detector-2026/

# │

# ├── app.py

# ├── main.py

# ├── train\_model.py

# ├── url\_features.py

# ├── download\_dataset.py

# ├── url\_model.pkl

# ├── confusion\_matrix.png

# ├── requirements.txt

# ├── README.md

# │

# └── data/

# &#x20;   ├── urls.csv

# &#x20;   └── urls\_small\_backup.csv

# ```

# 

# \## ⚠️ Limitations

# 

# \- The model is experimental and depends on its training dataset.

# \- High test accuracy does not guarantee real-world detection accuracy.

# \- New phishing techniques may not be recognized.

# \- A low-risk prediction does not guarantee that a website is safe.

# \- Independent validation is still required.

# 

# \## 👨‍💻 Author

# 

# \*\*Tharoon P\*\*

# 

# GitHub: https://github.com/tharoonparthiban

# 

# \---

# 

# \*Developed as a machine learning and cybersecurity portfolio project.\*

