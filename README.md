# Data Visualization with Matplotlib & Seaborn — Titanic

A set of clear, honest charts built from the Titanic passenger dataset (891 rows), created as a companion to the Titanic EDA project. Every chart states its finding in the title, starts bar y-axes at zero, carries a one-line takeaway with real numbers, and is saved as a PNG at 150 DPI.

## Deliverables

- `dataviz.ipynb` — executed Jupyter notebook (all code cells have visible outputs)
- `charts/` — 10 PNG charts (dpi=150)
- `takeaways.md` — one-line takeaway per chart with real numbers
- `README.md` — this file

## How to run

1. Open `dataviz.ipynb` in Jupyter, JupyterLab, VS Code, or Google Colab.
2. Restart the kernel and run all cells top-to-bottom.
   - Equivalent CLI: `python -m nbconvert --to notebook --execute --inplace dataviz.ipynb`
3. The notebook loads the Titanic dataset (seaborn, with the public CSV as fallback), cleans missing values sensibly, and regenerates the `charts/` PNGs.

No installation beyond the standard stack is required: `pandas`, `numpy`, `seaborn`, `matplotlib`.

## Cleaning choices (stated in the notebook)

- **Age** (~19.9% missing): filled with the median within each Pclass × Sex group; no rows dropped.
- **Embarked** (2 missing): filled with the mode (Southampton); no rows dropped.
- **Cabin/Deck** (~77% missing): not used in plots; left as-is; no rows dropped.
- No rows are dropped blindly; all 891 rows are retained.

## Charts (10 total)

| # | File | Type |
|---|------|------|
| 1 | `charts/01_age_histogram.png` | Histogram of Age with KDE overlay |
| 2 | `charts/02_fare_histogram.png` | Histogram of Fare (log x-axis, right-skewed) |
| 3 | `charts/03_age_box_by_pclass.png` | Box plot of Age by Pclass |
| 4 | `charts/04_fare_box_by_pclass.png` | Box plot of Fare by Pclass (log y-axis) |
| 5 | `charts/05_age_vs_fare_scatter.png` | Scatter plot of Age vs Fare, coloured by Survived |
| 6 | `charts/06_survival_by_sex.png` | Bar chart of survival rate by Sex (zero baseline) |
| 7 | `charts/07_survival_by_pclass_sex.png` | Grouped bar chart of survival rate by Pclass × Sex (zero baseline) |
| 8 | `charts/08_correlation_heatmap.png` | Correlation heatmap of numeric columns (coolwarm, centred at 0) |
| 9 | `charts/09_embarked_count.png` | Count plot of Embarked |
| 10 | `charts/10_age_violin_by_survived.png` | Violin plot of Age by survival outcome |

## Design notes

- Custom colour-blind-friendly palette (`Survived` = blue `#4C72B0`, `Did not survive` = orange `#DD8452`), applied across charts.
- Theme: `sns.set_theme(style="whitegrid", context="notebook")`.
- Every figure uses `plt.tight_layout()` and `plt.savefig(..., bbox_inches="tight", dpi=150)` before `plt.show()`.
- No 3D charts, no pie charts, no misleading red/green-only encodings.

## Limitations

- Correlations are associations, not causes; wording uses "was associated with", never "caused".
- Data come from a single historical event (891 passengers) and may not generalise.
- Fare and Age are right-skewed; log scales are used where noted.
