"""
generate_dataset.py
---------------------
Generates a synthetic dataset of phishing and legitimate URLs for
demonstration/training purposes. In a real project, you can replace
this with a real dataset such as:
- https://www.kaggle.com/datasets/eswarchandt/phishing-website-detector
- https://www.phishtank.com/ (legitimate phishing URL feeds)
"""

import pandas as pd
import random

random.seed(42)

# ---- Sample legitimate domains ----
legit_domains = [
    "google.com", "facebook.com", "amazon.com", "wikipedia.org",
    "github.com", "microsoft.com", "apple.com", "linkedin.com",
    "youtube.com", "instagram.com", "netflix.com", "twitter.com",
    "paypal.com", "spotify.com", "dropbox.com"
]

legit_paths = [
    "", "/login", "/home", "/about", "/products", "/contact",
    "/account/settings", "/search?q=python", "/user/profile",
    "/news/today", "/blog/post-1"
]

# ---- Phishing-style URL patterns ----
phishing_patterns = [
    "http://{brand}-login-verify.{tld}/secure/{rand}",
    "http://{brand}.{rand}.com/update-account",
    "http://192.168.{a}.{b}/{brand}/login.php",
    "http://secure-{brand}.{rand}-confirm.{tld}",
    "http://{brand}-account-verification.{tld}/login?id={rand}",
    "http://{rand}.{tld}/{brand}/wp-admin/verify.php",
    "https://{brand}-support.{rand}.{tld}/reset-password",
    "http://{brand}.{tld}.{rand2}.com/secure-login",
]

brands = ["paypal", "amazon", "facebook", "apple", "netflix", "bankofamerica",
          "google", "microsoft", "instagram", "chase"]

tlds = ["com", "net", "info", "xyz", "top", "online", "site"]


def random_string(n=8):
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    return "".join(random.choice(chars) for _ in range(n))


def generate_legit_url():
    domain = random.choice(legit_domains)
    path = random.choice(legit_paths)
    scheme = "https"
    return f"{scheme}://www.{domain}{path}"


def generate_phishing_url():
    pattern = random.choice(phishing_patterns)
    url = pattern.format(
        brand=random.choice(brands),
        tld=random.choice(tlds),
        rand=random_string(random.randint(4, 10)),
        rand2=random_string(4),
        a=random.randint(0, 255),
        b=random.randint(0, 255),
    )
    return url


def build_dataset(n_per_class=500):
    rows = []
    for _ in range(n_per_class):
        rows.append({"url": generate_legit_url(), "label": 0})  # 0 = legitimate
        rows.append({"url": generate_phishing_url(), "label": 1})  # 1 = phishing

    df = pd.DataFrame(rows)
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)  # shuffle
    return df


if __name__ == "__main__":
    df = build_dataset(n_per_class=500)
    df.to_csv("phishing_dataset.csv", index=False)
    print(f"Dataset created: {len(df)} rows")
    print(df.head())
    print("\nLabel distribution:")
    print(df["label"].value_counts())
