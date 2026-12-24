
import streamlit as st
import joblib

from urllib.parse import urlparse
from main import analyze_url
from url_features import extract_features


@st.cache_resource
def load_model():
    return joblib.load("url_model.pkl")


model = load_model()


st.set_page_config(
    page_title="URL Threat Detector",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ URL Threat Detector")
st.caption("Machine Learning Based Cybersecurity Project")

st.markdown("---")
st.subheader("Website Security Scanner")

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
            suspicious_probability = model.predict_proba(
                [features]
            )[0][class_index] * 100

            # Rule-based analysis
            result, score, findings = analyze_url(url)

            st.markdown("### Machine Learning Results")

            col1, col2 = st.columns(2)

            col1.metric(
                "ML Prediction",
                "SUSPICIOUS" if prediction == 1 else "LIKELY LEGITIMATE"
            )

            col2.metric(
                "Suspicious Probability",
                f"{suspicious_probability:.1f}%"
            )

            st.progress(int(suspicious_probability))

            if prediction == 1:
                st.error("⚠️ ML model detected suspicious patterns.")
            else:
                st.success("✅ ML model classified this URL as likely legitimate.")

            st.markdown("---")
            st.markdown("### Rule-Based Security Analysis")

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

            st.markdown("### Security Findings")

            if findings:
                for finding in findings:
                    st.write("🔸", finding)
            else:
                st.write("No configured warning indicators found.")

        except Exception as e:
            st.error(f"Scan failed: {e}")

        st.info(
            "This is an experimental model trained on a very small dataset. "
            "Its predictions do not guarantee website safety."
        )

st.markdown("---")
st.caption("Developed by Tharoon | URL Threat Detector 2026")
