# Phishing-URL-Detector
 machine learning project that detects phishing URLs using feature extraction (URL length, HTTPS, special characters, suspicious keywords) and Logistic Regression/Decision Tree classifiers. Combines Cybersecurity and ML concepts
---

## 📌 Project Overview

Phishing attacks often rely on disguised URLs that look similar to trusted websites. This project builds a classifier that analyzes a URL's structure — length, special characters, HTTPS usage, presence of IP addresses, suspicious keywords, etc. — and predicts whether the URL is likely **malicious (phishing)** or **safe (legitimate)**.

---

## 🎯 Objectives

- Extract meaningful security features from raw URLs
- Train and compare ML models (Logistic Regression & Decision Tree)
- Build a simple command-line tool to check any URL in real time
- Demonstrate the intersection of **Machine Learning** and **Cybersecurity**

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3 |
| ML Library | scikit-learn |
| Data Handling | pandas |
| Model Storage | joblib |

---

## 📁 Project Structure

```
phishing-url-detector/
│
├── generate_dataset.py     # Creates a sample dataset of phishing & legitimate URLs
├── feature_extraction.py   # Extracts security features from a URL
├── train_model.py          # Trains & evaluates ML models, saves best model
├── predict_url.py          # CLI tool to classify a new URL
├── requirements.txt        # Python dependencies
└── README.md                # Project documentation
```

---

## 🔍 Features Extracted from Each URL

| Feature | Description |
|---|---|
| `url_length` | Total length of the URL |
| `domain_length` | Length of the domain name |
| `count_dots` | Number of `.` characters |
| `count_hyphens` | Number of `-` characters |
| `count_at_symbols` | Number of `@` characters |
| `count_subdomains` | Number of subdomains |
| `has_https` | Whether the URL uses HTTPS |
| `has_ip_address` | Whether domain is an IP address instead of a name |
| `has_suspicious_words` | Presence of words like "login", "verify", "secure" |
| `has_double_slash_redirect` | Suspicious `//` redirect pattern |

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/Vamshi70135/phishing-url-detector.git
cd phishing-url-detector
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate the dataset
```bash
python generate_dataset.py
```

### 4. Train the model
```bash
python train_model.py
```

### 5. Test a URL
```bash
python predict_url.py "http://paypal-login-verify.xyz/secure/abc123"
```

**Sample Output:**
```
URL: http://paypal-login-verify.xyz/secure/abc123
Prediction: PHISHING ⚠️
Confidence: 99.72%
```

---

## 📊 Model Performance

Both **Logistic Regression** and **Decision Tree** models were trained and evaluated on an 80/20 train-test split, achieving high accuracy on the generated dataset. The best-performing model is automatically saved as `phishing_model.pkl`.

---

## 🚀 Future Improvements

- Train on a real-world dataset (e.g., PhishTank, Kaggle phishing datasets)
- Add more advanced features (WHOIS domain age, SSL certificate validity)
- Build a simple web UI using Flask/Streamlit
- Integrate as a browser extension for real-time URL checking

---

## ⚠️ Disclaimer

This project is for **educational purposes only**. The dataset used here is synthetically generated for demonstration. For production use, train on verified real-world phishing datasets.

---

## 👨‍💻 Author

**Paripelli Vamshi**
[GitHub](https://github.com/Vamshi70135) | [LinkedIn](https://www.linkedin.com/in/paripelli-vamshi-8018002a3/)
