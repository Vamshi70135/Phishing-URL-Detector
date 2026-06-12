"""
feature_extraction.py
-----------------------
Extracts security-relevant features from a URL string that can help
distinguish phishing URLs from legitimate ones.
"""

import re
from urllib.parse import urlparse


SUSPICIOUS_WORDS = [
    "login", "verify", "secure", "account", "update", "confirm",
    "signin", "banking", "password", "reset"
]


def has_ip_address(url: str) -> int:
    """Check if the domain is an IP address instead of a normal domain name."""
    domain = urlparse(url).netloc
    ip_pattern = r"^(\d{1,3}\.){3}\d{1,3}"
    return 1 if re.match(ip_pattern, domain) else 0


def count_dots(url: str) -> int:
    return url.count(".")


def count_hyphens(url: str) -> int:
    return url.count("-")


def count_at_symbols(url: str) -> int:
    return url.count("@")


def has_https(url: str) -> int:
    return 1 if urlparse(url).scheme == "https" else 0


def url_length(url: str) -> int:
    return len(url)


def domain_length(url: str) -> int:
    return len(urlparse(url).netloc)


def has_suspicious_words(url: str) -> int:
    url_lower = url.lower()
    return 1 if any(word in url_lower for word in SUSPICIOUS_WORDS) else 0


def count_subdomains(url: str) -> int:
    netloc = urlparse(url).netloc
    # Remove port if present
    netloc = netloc.split(":")[0]
    parts = netloc.split(".")
    # e.g. www.example.com -> 3 parts -> 1 subdomain (www)
    return max(0, len(parts) - 2)


def has_double_slash_redirect(url: str) -> int:
    """Check for '//' appearing after the protocol (suspicious redirect)."""
    pos = url.find("://")
    if pos == -1:
        return 0
    return 1 if "//" in url[pos + 3:] else 0


def extract_features(url: str) -> dict:
    """Return a dictionary of all extracted features for a single URL."""
    return {
        "url_length": url_length(url),
        "domain_length": domain_length(url),
        "count_dots": count_dots(url),
        "count_hyphens": count_hyphens(url),
        "count_at_symbols": count_at_symbols(url),
        "count_subdomains": count_subdomains(url),
        "has_https": has_https(url),
        "has_ip_address": has_ip_address(url),
        "has_suspicious_words": has_suspicious_words(url),
        "has_double_slash_redirect": has_double_slash_redirect(url),
    }


if __name__ == "__main__":
    test_urls = [
        "https://www.google.com/search?q=test",
        "http://paypal-login-verify.xyz/secure/abc123",
        "http://192.168.0.1/account/login.php",
    ]
    for u in test_urls:
        print(u)
        print(extract_features(u))
        print()
