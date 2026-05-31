"""
train_model.py
Train a Random Forest classifier on a phishing URL dataset and save the model.

Dataset expected: data/phishing_dataset.csv
    Columns: url, label   (label: 1 = phishing, 0 = legitimate)

Usage:
    python train_model.py
"""

import os
import pickle
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, classification_report, confusion_matrix
)
from feature_extractor import extract_features, features_to_list


# ── Config ───────────────────────────────────────────────────────────────────
DATASET_PATH = "data/phishing_dataset.csv"
MODEL_PATH   = "model/phishing_model.pkl"
TEST_SIZE    = 0.2
RANDOM_STATE = 42


def load_and_extract(path: str):
    print(f"[INFO] Loading dataset from {path}...")
    df = pd.read_csv(path)
    print(f"[INFO] Dataset shape: {df.shape}")
    print(f"[INFO] Label distribution:\n{df['label'].value_counts()}")

    print("[INFO] Extracting features (this may take a minute)...")
    X, y = [], []
    for _, row in df.iterrows():
        feats = extract_features(str(row["url"]))
        X.append(features_to_list(feats))
        y.append(int(row["label"]))

    return X, y


def train(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
    )
    print(f"[INFO] Train size: {len(X_train)}  |  Test size: {len(X_test)}")

    clf = RandomForestClassifier(
        n_estimators=100,
        max_depth=None,
        min_samples_split=2,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )
    print("[INFO] Training Random Forest...")
    clf.fit(X_train, y_train)

    y_pred = clf.predict(X_test)
    print("\n── Evaluation ──────────────────────────────────────")
    print(f"Accuracy : {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred):.4f}")
    print(f"Recall   : {recall_score(y_test, y_pred):.4f}")
    print(f"F1 Score : {f1_score(y_test, y_pred):.4f}")
    print("\nClassification Report:\n")
    print(classification_report(y_test, y_pred, target_names=["Legitimate", "Phishing"]))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

    return clf


def save_model(clf, path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        pickle.dump(clf, f)
    print(f"\n[INFO] Model saved to {path}")


def generate_demo_model():
    """
    If no dataset is available, create a lightweight demo model
    trained on a small synthetic dataset so the Flask app runs immediately.
    """
    import random
    random.seed(42)

    legit_urls = [
        "https://www.google.com", "https://github.com", "https://stackoverflow.com",
        "https://wikipedia.org", "https://python.org", "https://amazon.com",
        "https://youtube.com/watch?v=abc123", "https://linkedin.com/in/user",
        "https://twitter.com/home", "https://reddit.com/r/python",
        "https://docs.python.org/3/", "https://flask.palletsprojects.com",
        "https://scikit-learn.org/stable/", "https://pandas.pydata.org",
        "https://numpy.org", "https://medium.com", "https://dev.to",
        "https://news.ycombinator.com", "https://arxiv.org", "https://coursera.org",
    ] * 25  # 500 samples

    phish_urls = [
        "http://paypal-secure-login.tk/verify/account?user=123",
        "http://amazon-update.xyz/confirm-password?redirect=evil",
        "https://microsoft-support.click/login/verify",
        "http://192.168.1.1/secure/bank/login",
        "http://ebay-winner-prize.ml/claim?token=abc",
        "https://secure-banking-update.gq/account",
        "http://signin-apple-id.cf/verify?id=user",
        "https://free-iphone-winner.top/claim",
        "http://paypal.account-confirm.tk/login",
        "https://update-your-bank-info.xyz/secure",
        "http://login-verify-account-secure.ml/",
        "https://microsoft.account-confirm.gq/signin",
        "http://ebay-verify-password-login.tk/account",
        "https://amazon.secure-confirm-account.xyz/",
        "http://apple-id-confirm-login.cf/verify",
        "https://free-gift-winner-claim.top/now",
        "http://123.45.67.89/login/verify/account",
        "https://paypa1-secure.tk/signin?redirect=home",
        "http://g00gle-secure.ml/account/verify",
        "http://secure-banking-confirm.pw/update",
    ] * 25  # 500 samples

    all_urls = [(u, 0) for u in legit_urls] + [(u, 1) for u in phish_urls]
    random.shuffle(all_urls)

    X = [features_to_list(extract_features(u)) for u, _ in all_urls]
    y = [label for _, label in all_urls]

    return train(X, y)


if __name__ == "__main__":
    if os.path.exists(DATASET_PATH):
        X, y = load_and_extract(DATASET_PATH)
        clf = train(X, y)
    else:
        print(f"[WARN] Dataset not found at '{DATASET_PATH}'.")
        print("[INFO] Generating demo model from synthetic data...")
        clf = generate_demo_model()

    save_model(clf, MODEL_PATH)
    print("\n[DONE] Training complete. Run `python app.py` to start the server.")