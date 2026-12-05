"""Train the Titanic survival Decision Tree and save artifacts for the Streamlit app.

Trains a DecisionTreeClassifier(max_depth=4, random_state=42) to predict survival
from pclass, sex, age, and fare. Saves:
  - model.joblib   : the trained scikit-learn model
  - features.json  : ordered list of feature names used in training
  - metrics.json   : test accuracy and baseline (most-frequent) accuracy

No real customer data is used; the Titanic dataset is a public historical dataset.
"""
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Resolve paths relative to this script so the app and training never drift apart.
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.joblib"
FEATURES_PATH = BASE_DIR / "features.json"
METRICS_PATH = BASE_DIR / "metrics.json"

# Feature order must be identical between training and the app.
FEATURES = ["pclass", "sex", "age", "fare"]


def load_data():
    """Load Titanic data from seaborn, with a public CSV fallback."""
    try:
        df = sns.load_dataset("titanic")[["survived", "pclass", "sex", "age", "fare"]].copy()
        print("Loaded Titanic dataset from seaborn.")
    except Exception as exc:  # pragma: no cover - fallback path
        print(f"Seaborn load failed ({exc}); using public CSV fallback.")
        url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
        df = pd.read_csv(url)
        df = df.rename(columns={
            "Survived": "survived",
            "Pclass": "pclass",
            "Sex": "sex",
            "Age": "age",
            "Fare": "fare",
        })[["survived", "pclass", "sex", "age", "fare"]]
    return df


def main():
    df = load_data()

    print("Shape before cleaning:", df.shape)
    print("Missing values before cleaning:")
    print(df.isnull().sum())

    # Prepare: drop rows with missing values (age is the main gap).
    df = df.dropna().reset_index(drop=True)
    print("Shape after dropna():", df.shape)
    print("Rows removed by dropna:", 891 - len(df))

    # Encode sex: female = 1, male = 0
    df["sex"] = (df["sex"] == "female").astype(int)

    X = df[FEATURES]
    y = df["survived"]

    # Split: stratified 80/20 train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"Train size: {len(X_train)}, Test size: {len(X_test)}")
    print(f"Train survival rate: {y_train.mean():.4f}")
    print(f"Test survival rate:  {y_test.mean():.4f}")

    # Baseline: always predict the most frequent outcome
    dummy = DummyClassifier(strategy="most_frequent", random_state=42)
    dummy.fit(X_train, y_train)
    baseline_pred = dummy.predict(X_test)
    baseline_acc = accuracy_score(y_test, baseline_pred)
    print(f"Baseline (most-frequent) test accuracy: {baseline_acc:.4f}")

    # Train Decision Tree on training data only
    model = DecisionTreeClassifier(max_depth=4, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate on test set
    y_pred = model.predict(X_test)
    test_acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    print(f"Decision Tree test accuracy: {test_acc:.4f}")
    print("Confusion matrix (rows=actual, cols=predicted):")
    print(cm)

    # Save artifacts
    joblib.dump(model, MODEL_PATH)
    with open(FEATURES_PATH, "w") as f:
        json.dump(FEATURES, f)
    with open(METRICS_PATH, "w") as f:
        json.dump({
            "test_accuracy": float(test_acc),
            "baseline_accuracy": float(baseline_acc),
            "n_test": int(len(X_test)),
            "n_train": int(len(X_train)),
        }, f, indent=2)

    print(f"\nSaved model to {MODEL_PATH}")
    print(f"Saved features to {FEATURES_PATH}: {FEATURES}")
    print(f"Saved metrics to {METRICS_PATH}")


if __name__ == "__main__":
    main()
