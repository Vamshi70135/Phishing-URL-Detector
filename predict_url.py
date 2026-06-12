"""
predict_url.py
-----------------
Command-line tool to check whether a given URL is likely
phishing or legitimate, using the trained model.

Usage:
    python predict_url.py "http://example.com"
"""

import sys
import joblib
import pandas as pd

from feature_extraction import extract_features


def predict(url: str, model_path="phishing_model.pkl"):
    model = joblib.load(model_path)
    features = extract_features(url)
    X = pd.DataFrame([features])
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0]

    label = "PHISHING ⚠️" if prediction == 1 else "LEGITIMATE ✅"
    confidence = probability[prediction] * 100

    print(f"\nURL: {url}")
    print(f"Prediction: {label}")
    print(f"Confidence: {confidence:.2f}%")
    print("\nExtracted Features:")
    for k, v in features.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python predict_url.py <url>")
        sys.exit(1)

    test_url = sys.argv[1]
    predict(test_url)
