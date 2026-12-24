
import re
import ipaddress
from urllib.parse import urlparse

def analyze_url(url):
    score = 0
    findings = []

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    if not hostname:
        return "INVALID", 100, ["Invalid hostname"]

    if parsed.scheme == "http":
        score += 10
        findings.append("Unencrypted HTTP")

    if len(url) > 100:
        score += 15
        findings.append("Unusually long URL")

    if "@" in url:
        score += 25
        findings.append("Contains @ symbol")

    try:
        ipaddress.ip_address(hostname)
        score += 25
        findings.append("IP address used as hostname")
    except ValueError:
        pass

    suspicious_words = [
        "login", "verify", "update",
        "secure", "account", "password"
    ]

    for word in suspicious_words:
        if re.search(word, url, re.IGNORECASE):
            score += 10
            findings.append(f"Suspicious keyword: {word}")

    score = min(score, 100)

    if score >= 50:
        result = "HIGH RISK"
    elif score >= 25:
        result = "SUSPICIOUS"
    else:
        result = "LOW RISK"

    return result, score, findings


if __name__ == "__main__":
    print("=== URL THREAT DETECTOR ===")

    url = input("Enter website URL: ")

    result, score, findings = analyze_url(url)

    print("\nDetection Result:", result)
    print("Risk Score:", score, "/100")

    print("\nFindings:")

    if findings:
        for item in findings:
            print("-", item)
    else:
        print("No configured warning indicators found.")

    print("\nNote: This heuristic tool cannot guarantee website safety.")
