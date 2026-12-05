"""Streamlit app: Titanic survival prediction using a trained Decision Tree.

Wraps a joblib-serialized scikit-learn DecisionTreeClassifier and exposes sliders
for user input. No personal data is collected or stored.
"""
import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# Resolve artifact paths relative to this script (no hard-coded absolute paths).
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.joblib"
FEATURES_PATH = BASE_DIR / "features.json"
METRICS_PATH = BASE_DIR / "metrics.json"

st.set_page_config(page_title="Titanic Survival Predictor", layout="centered")

st.title("Titanic Survival Predictor")
st.write(
    "Predict whether a Titanic passenger would have survived, based on their "
    "passenger class, sex, age, and fare. Powered by a scikit-learn Decision Tree."
)

# ---------------------------------------------------------------------------
# Load saved metrics (test accuracy & baseline) for display
# ---------------------------------------------------------------------------
if METRICS_PATH.exists():
    with open(METRICS_PATH, "r") as f:
        metrics = json.load(f)
    test_acc = metrics.get("test_accuracy", None)
    baseline_acc = metrics.get("baseline_accuracy", None)
else:
    metrics = {}
    test_acc = None
    baseline_acc = None

# Show model performance metrics
col1, col2 = st.columns(2)
with col1:
    st.metric("Model test accuracy", f"{test_acc:.1%}" if test_acc is not None else "n/a")
with col2:
    st.metric("Baseline accuracy (most frequent)", f"{baseline_acc:.1%}" if baseline_acc is not None else "n/a")

# ---------------------------------------------------------------------------
# Load the trained model once (cached) so the app stays fast
# ---------------------------------------------------------------------------
@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        return None
    return joblib.load(MODEL_PATH)


model = load_model()

# ---------------------------------------------------------------------------
# Load the exact feature order used in training
# ---------------------------------------------------------------------------
if FEATURES_PATH.exists():
    with open(FEATURES_PATH, "r") as f:
        features = json.load(f)
else:
    features = ["pclass", "sex", "age", "fare"]

# ---------------------------------------------------------------------------
# Friendly message if the model file is missing
# ---------------------------------------------------------------------------
if model is None:
    st.error(
        "Model file (`model.joblib`) not found. Please run `python train_model.py` "
        "first to train and save the model."
    )
    st.stop()

# ---------------------------------------------------------------------------
# Input controls
# ---------------------------------------------------------------------------
st.subheader("Enter passenger details")

pclass = st.selectbox("Passenger class", options=[1, 2, 3], index=0, help="1 = First, 2 = Second, 3 = Third")
sex_label = st.radio("Sex", options=["female", "male"], index=0, horizontal=True)
sex = 1 if sex_label == "female" else 0  # female = 1, male = 0 (matches training)
age = st.slider("Age (years)", min_value=0, max_value=80, value=30, step=1)
fare = st.slider("Fare (£)", min_value=0.0, max_value=520.0, value=32.2, step=0.1,
                 help="Ticket price in pounds. Max observed on Titanic was about £512.")

# ---------------------------------------------------------------------------
# Input validation
# ---------------------------------------------------------------------------
errors = []
if not (0 <= pclass <= 3):
    errors.append("Passenger class must be 1, 2, or 3.")
if not (0 <= age <= 80):
    errors.append("Age must be between 0 and 80.")
if not (0.0 <= fare <= 520.0):
    errors.append("Fare must be between £0 and £520.")

if errors:
    for err in errors:
        st.warning(err)
    st.stop()

# ---------------------------------------------------------------------------
# Build input DataFrame in the exact feature order from training
# ---------------------------------------------------------------------------
input_df = pd.DataFrame(
    [[pclass, sex, age, fare]],
    columns=features,
)

# ---------------------------------------------------------------------------
# Predict button
# ---------------------------------------------------------------------------
if st.button("Predict", type="primary"):
    prediction = model.predict(input_df)[0]
    proba = model.predict_proba(input_df)[0]
    # proba corresponds to classes [0, 1]; index 1 = survived
    survived_proba = float(proba[1])

    st.subheader("Prediction result")
    if prediction == 1:
        st.success("Predicted: Survived", icon="✅")
    else:
        st.error("Predicted: Did not survive", icon="❌")

    st.write(f"Predicted probability of survival: **{survived_proba:.1%}**")
    st.progress(survived_proba)

    st.caption(
        "This is a practice model trained on historical Titanic data. It shows "
        "associations, not causes, and is for learning purposes only."
    )

# ---------------------------------------------------------------------------
# Feature importances explanation
# ---------------------------------------------------------------------------
st.subheader("What drives the prediction?")
importance = pd.Series(model.feature_importances_, index=features).sort_values(ascending=False)
st.bar_chart(importance)
st.caption("Higher importance = the feature influenced the model's splits more.")

# ---------------------------------------------------------------------------
# About this model
# ---------------------------------------------------------------------------
with st.expander("About this model"):
    st.write(
        "- **Data source:** Titanic dataset (seaborn / public historical data), "
        "columns: survived, pclass, sex, age, fare."
        "\n- **Model type:** Decision Tree classifier, max_depth=4, random_state=42."
        f"\n- **Test accuracy:** {test_acc:.1%}" if test_acc is not None
        else "\n- **Test accuracy:** n/a"
        + (
            f"\n- **Baseline accuracy (most frequent):** {baseline_acc:.1%}"
            if baseline_acc is not None
            else ""
        )
        + "."
        "\n- **Limitations:** uses only 4 features; trained on a small historical "
        "dataset (714 passengers after cleaning); shows associations, not causes; "
        "for learning purposes only."
    )

# ---------------------------------------------------------------------------
# Privacy footer
# ---------------------------------------------------------------------------
st.divider()
st.caption(
    "This is a practice app. Do not enter personal data. Nothing is stored."
)
