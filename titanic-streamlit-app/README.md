# Titanic Survival Predictor — Streamlit App

A small Streamlit web app that wraps a trained scikit-learn Decision Tree classifier
to predict whether a Titanic passenger would have survived. Provide passenger class,
sex, age, and fare, and get a live prediction with probability.

## Repository structure

| File | Description |
|------|-------------|
| `app.py` | Streamlit app with input controls and live prediction |
| `train_model.py` | Trains and saves the model; prints metrics |
| `model.joblib` | Saved Decision Tree model (committed to the repo) |
| `features.json` | Ordered list of feature names used in training |
| `metrics.json` | Test accuracy and baseline accuracy |
| `requirements.txt` | Pinned dependency versions |
| `README.md` | This file |
| `.gitignore` | Ignores `__pycache__`, `.venv`, etc. (does NOT ignore `model.joblib`) |

## How to run locally

1. Clone or download this repository.
2. Open a terminal in the `titanic-streamlit-app/` folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Train and save the model:

   ```bash
   python train_model.py
   ```

   This creates `model.joblib`, `features.json`, and `metrics.json`, and prints the
   test accuracy and baseline accuracy.

5. Run the app:

   ```bash
   streamlit run app.py
   ```

6. Open the URL shown by Streamlit (usually `http://localhost:8501`) in your browser.

## How to deploy on Streamlit Community Cloud

1. Push this folder (or a repository containing it) to GitHub.
2. Go to https://share.streamlit.io and sign in with your GitHub account.
3. Click "New app" and select your repository, branch, and `app.py` as the main file.
4. Click "Deploy." Streamlit Community Cloud will install `requirements.txt` and launch
   the app.
5. You **must deploy the app yourself** and take the prediction screenshot for
   submission.

**Live app:** [placeholder — fill in your Streamlit Community Cloud URL here]

## Model details and metrics

- **Dataset:** Titanic (seaborn / public historical data). Columns used:
  `survived`, `pclass`, `sex`, `age`, `fare`.
- **Preprocessing:** `dropna()` (removes rows with missing age); `sex` encoded as
  `female = 1`, `male = 0`.
- **Features (exact order):** `["pclass", "sex", "age", "fare"]`.
- **Split:** `train_test_split(test_size=0.2, random_state=42, stratify=y)`.
- **Model:** `DecisionTreeClassifier(max_depth=4, random_state=42)`, fit on training
  data only.
- **Test accuracy:** **79.72%** (114 of 143 test passengers correct).
- **Baseline accuracy:** **59.44%** (always predicting "did not survive").
- **Improvement over baseline:** **20.28 percentage points**.
- **Feature importances:** sex 0.5451, pclass 0.2350, age 0.1376, fare 0.0824.

## Limitations

- Uses only 4 features; real survival depended on many more factors.
- Trained on a small historical dataset (714 passengers after cleaning).
- Shows associations, not causes; does not prove what caused survival.
- Historical Titanic data may not generalise to other contexts.
- For learning purposes only; not a production decision-making tool.

## Privacy

This is a practice app. Do not enter personal data. Nothing is stored. The app does
not collect or transmit any personal information.
