# Project 04: First Machine Learning Classifier

A Decision Tree classifier trained to predict Titanic passenger survival, tested on unseen data, and compared against a simple baseline. Built with scikit-learn.

## Deliverables

| File | Description |
|------|-------------|
| `ml_classifier.ipynb` | Executed Jupyter notebook (all code cells have visible outputs) |
| `summary.md` | Short written summary (150–250 words) of what was learned |
| `README.md` | This file |
| `charts/` | 4 PNG charts (dpi=150) |

## How to run

1. Open `ml_classifier.ipynb` in Jupyter, JupyterLab, VS Code, or Google Colab.
2. Restart the kernel and run all cells top-to-bottom.
   - CLI equivalent: `python -m nbconvert --to notebook --execute --inplace ml_classifier.ipynb`
3. The notebook loads the Titanic dataset (seaborn, with the public CSV as fallback), keeps columns `survived, pclass, sex, age, fare`, cleans missing values, trains and evaluates a Decision Tree, and writes charts to `charts/`.

## Requirements

`pandas`, `numpy`, `seaborn`, `scikit-learn`, `matplotlib`. The notebook sets `np.random.seed(42)` and `random_state=42` throughout for reproducibility.

## Charts (4)

1. `charts/01_confusion_matrix.png` — Confusion matrix heatmap (labelled cells)
2. `charts/02_depth_vs_accuracy.png` — Training vs test accuracy by `max_depth` (1–12)
3. `charts/03_feature_importance.png` — Feature importance bar chart
4. `charts/04_tree_visualisation.png` — Decision tree visualisation (max_depth=4)

## Data note

The Titanic dataset is a public historical dataset used here purely as a learning example. No private or real customer data is involved. Columns used: `survived`, `pclass`, `sex`, `age`, `fare`.

## Key results (from the notebook)

- Test accuracy (depth 4): **79.72%** vs baseline **59.44%** (improvement of **20.28 percentage points**)
- Test accuracy peaks at **max_depth = 3 (81.12%)**; deeper trees overfit
- Top feature: **sex** (importance **0.5451**), then pclass (**0.2350**), age (**0.1376**), fare (**0.0824**)
- Confusion matrix (test set): 72 true negatives, 13 false positives, 16 false negatives, 42 true positives
