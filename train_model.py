"""
train_model.py
-----------------
Loads the dataset, extracts features from each URL, trains and
compares a Logistic Regression model and a Decision Tree model,
and saves the best model to disk using joblib.
"""

import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from feature_extraction import extract_features


def load_data(csv_path="phishing_dataset.csv"):
    df = pd.read_csv(csv_path)
    return df


def build_feature_matrix(df):
    feature_rows = [extract_features(url) for url in df["url"]]
    X = pd.DataFrame(feature_rows)
    y = df["label"]
    return X, y


def train_and_evaluate(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Decision Tree": DecisionTreeClassifier(max_depth=6, random_state=42),
    }

    best_model = None
    best_score = -1
    best_name = ""

    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)

        print(f"\n===== {name} =====")
        print(f"Accuracy: {acc:.4f}")
        print("Classification Report:")
        print(classification_report(y_test, preds, target_names=["Legitimate", "Phishing"]))
        print("Confusion Matrix:")
        print(confusion_matrix(y_test, preds))

        if acc > best_score:
            best_score = acc
            best_model = model
            best_name = name

    print(f"\nBest model: {best_name} (Accuracy: {best_score:.4f})")
    return best_model, best_name


if __name__ == "__main__":
    df = load_data()
    X, y = build_feature_matrix(df)

    print("Feature columns:", list(X.columns))
    print("Dataset size:", len(df))

    best_model, best_name = train_and_evaluate(X, y)

    joblib.dump(best_model, "phishing_model.pkl")
    print(f"\nSaved best model ({best_name}) to phishing_model.pkl")
