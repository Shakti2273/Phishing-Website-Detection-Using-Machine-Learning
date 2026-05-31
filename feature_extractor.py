"""
feature_extractor.py
Extracts 30 features from a URL for phishing detection.
"""

import re
import urllib.parse
from ipaddress import ip_address


def extract_features(url: str) -> dict:
    features = {}

    try:
        parsed = urllib.parse.urlparse(url)
        domain = parsed.netloc
        path = parsed.path
        query = parsed.query
    except Exception:
        domain, path, query = "", "", ""

    # ── URL-level features ──────────────────────────────────────────────────
    features["url_length"] = len(url)
    features["url_length_flag"] = 1 if len(url) > 75 else 0          # long URLs suspicious

    features["has_ip_address"] = _has_ip(domain)
    features["has_at_symbol"] = 1 if "@" in url else 0
    features["has_double_slash"] = 1 if "//" in path else 0
    features["has_dash_in_domain"] = 1 if "-" in domain else 0
    features["subdomain_count"] = domain.count(".") - 1 if domain else 0
    features["multi_subdomain"] = 1 if features["subdomain_count"] > 1 else 0

    features["uses_https"] = 1 if parsed.scheme == "https" else 0
    features["uses_http"]  = 1 if parsed.scheme == "http"  else 0

    features["dot_count"] = url.count(".")
    features["slash_count"] = url.count("/")
    features["question_count"] = url.count("?")
    features["equal_count"] = url.count("=")
    features["ampersand_count"] = url.count("&")
    features["percent_count"] = url.count("%")
    features["hash_count"] = url.count("#")
    features["tilde_count"] = url.count("~")
    features["underscore_count"] = url.count("_")

    # ── Domain features ─────────────────────────────────────────────────────
    tld = domain.split(".")[-1] if "." in domain else ""
    suspicious_tlds = {"tk", "ml", "ga", "cf", "gq", "xyz", "top", "click", "link", "pw"}
    features["suspicious_tld"] = 1 if tld.lower() in suspicious_tlds else 0

    features["domain_length"] = len(domain)
    features["domain_length_flag"] = 1 if len(domain) > 30 else 0

    # ── Keyword features ────────────────────────────────────────────────────
    phish_keywords = [
        "login", "signin", "verify", "secure", "account", "update",
        "banking", "confirm", "password", "paypal", "ebay", "amazon",
        "apple", "microsoft", "support", "free", "prize", "winner"
    ]
    lower_url = url.lower()
    features["keyword_count"] = sum(1 for k in phish_keywords if k in lower_url)
    features["has_phish_keyword"] = 1 if features["keyword_count"] > 0 else 0

    # ── Path features ───────────────────────────────────────────────────────
    features["path_length"] = len(path)
    features["query_length"] = len(query)
    features["num_query_params"] = len(query.split("&")) if query else 0
    features["has_encoded_chars"] = 1 if "%" in url else 0

    # ── Digit ratio ─────────────────────────────────────────────────────────
    digits = sum(c.isdigit() for c in url)
    features["digit_ratio"] = round(digits / len(url), 4) if url else 0

    return features


def features_to_list(features: dict) -> list:
    """Return features as an ordered list (same order every time)."""
    return list(features.values())


def _has_ip(domain: str) -> int:
    try:
        ip_address(domain)
        return 1
    except ValueError:
        return 0


# ── Quick test ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    test_urls = [
        "https://www.google.com",
        "http://paypal-secure-login.tk/verify/account?id=123",
        "https://amazon-update.xyz/confirm-password",
    ]
    for u in test_urls:
        f = extract_features(u)
        print(f"\nURL: {u}")
        for k, v in f.items():
            print(f"  {k}: {v}")