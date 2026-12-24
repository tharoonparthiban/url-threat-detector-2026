import ipaddress
from urllib.parse import urlparse


def extract_features(url):
    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    return " ".join([
        url.lower(),
        f"length_{len(url)}",
        f"ip_{has_ip}",
        f"dots_{url.count('.')}",
        f"hyphens_{url.count('-')}",
        f"digits_{sum(c.isdigit() for c in url)}"
    ])