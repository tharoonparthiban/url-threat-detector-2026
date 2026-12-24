
import streamlit as st
from urllib.parse import urlparse
from main import analyze_url

st.set_page_config(
    page_title="URL Threat Detector",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ URL Threat Detector")
st.caption("Machine Learning Based Cybersecurity Project")

st.markdown("---")
st.subheader("Website Security Scanner")

# Form supports Enter key submission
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
            result, score, findings = analyze_url(url)

            st.markdown("### Scan Results")

            col1, col2 = st.columns(2)

            col1.metric("Risk Score", f"{score}/100")
            col2.metric("Detection", result)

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
            "This heuristic tool cannot guarantee website safety."
        )

st.markdown("---")
st.caption("Developed by Tharoon | URL Threat Detector 2026")
