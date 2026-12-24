
import streamlit as st
import joblib

from pathlib import Path
from urllib.parse import urlparse

from main import analyze_url
from url_features import extract_features


# Configure Streamlit first
st.set_page_config(
    page_title="URL Threat Detector",
    page_icon="🛡️",
    layout="centered"
)


# Load trained ML model
@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "url_model.pkl"
    return joblib.load(model_path)


st.title("🛡️ URL Threat Detector")
st.caption("Machine Learning Based Cybersecurity Project")

st.markdown("---")
st.subheader("Website Security Scanner")

# Load model with error handling
try:
    model = load_model()
except Exception as e:
    st.error(f"Could not load ML model: {e}")
    st.stop()


# URL input form
with st.form("url_scanner"):
    url = st.text_input(
        "Enter website URL",
        placeholder="https://example.com"
    )

    submitted = st.form_submit_button(
        "Scan URL",
        use_container_width=True
    )


if submitted:
    url = url.strip()
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        st.error("Please enter a valid HTTP or HTTPS URL.")

    else:
        try:
            # Machine Learning prediction
            features = extract_features(url)

            prediction = int(model.predict([features])[0])

            class_index = list(model.classes_).index(1)

            suspicious_probability = (
                model.predict_proba([features])[0][class_index] * 100
            )

            # Rule-based analysis
            result, score, findings = analyze_url(url)

            # ML results
            st.markdown("## Machine Learning Results")

            col1, col2 = st.columns(2)

            col1.metric(
                "ML Prediction",
                "SUSPICIOUS" if prediction == 1
                else "LIKELY LEGITIMATE"
            )

            col2.metric(
                "Suspicious Probability",
                f"{suspicious_probability:.1f}%"
            )

            st.progress(suspicious_probability / 100)

            if prediction == 1:
                st.error("⚠️ ML model detected suspicious patterns.")
            else:
                st.success(
                    "✅ ML model classified this URL as likely legitimate."
                )

            # Rule-based results
            st.markdown("---")
            st.markdown("## Rule-Based Security Analysis")

            col3, col4 = st.columns(2)

            col3.metric("Risk Score", f"{score}/100")
            col4.metric("Rule-Based Detection", result)

            st.progress(score / 100)

            if result == "HIGH RISK":
                st.error("⚠️ High Risk URL Detected")
            elif result == "SUSPICIOUS":
                st.warning("⚠️ Suspicious URL Detected")
            else:
                st.success("✅ Low Risk URL")

            # Security findings
            st.markdown("## Security Findings")

            if findings:
                for finding in findings:
                    st.write("🔸", finding)
            else:
                st.write("No configured warning indicators found.")

            # Combined interpretation
            st.markdown("---")
            st.markdown("## Overall Assessment")

            if prediction == 1 or result != "LOW RISK":
                st.warning(
                    "Potential security concerns detected. "
                    "Exercise caution before visiting this URL."
                )
            else:
                st.success(
                    "No configured warning indicators were detected. "
                    "This does not guarantee that the URL is safe."
                )

        except Exception as e:
            st.error(f"Scan failed: {e}")


st.markdown("---")

st.info(
    "This experimental detector uses a machine learning model trained "
    "on the PhiUSIIL dataset and independent rule-based checks. "
    "Predictions and probabilities are not guarantees of website safety."
)

st.caption("Developed by Tharoon | URL Threat Detector 2026")
