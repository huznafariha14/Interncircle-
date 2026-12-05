# Customer Churn / Sales Trend Analysis

Analyse a simulated e-commerce sales dataset to find revenue trends, best-performing categories, and the most valuable customers, then recommend actions supported by the numbers.

## Deliverables

| File | Description |
|------|-------------|
| `sales_analysis.ipynb` | Executed Jupyter notebook (all code cells have visible outputs) |
| `sales_data.csv` | Generated simulated dataset (5,000 orders, 745 customers) |
| `business_brief.md` | One-page business brief (~300–400 words) |
| `business_brief.pdf` | Same brief exported to PDF (exactly one page) |
| `data_note.md` | Note that data is simulated, not public or real, with method and seed |
| `charts/` | 6 PNG charts (dpi=150) |
| `README.md` | This file |

## How to run

1. Open `sales_analysis.ipynb` in Jupyter, JupyterLab, VS Code, or Google Colab.
2. Restart the kernel and run all cells top-to-bottom.
   - CLI equivalent: `python -m nbconvert --to notebook --execute --inplace sales_analysis.ipynb`
3. The notebook reads `sales_data.csv`, cleans it, engineers features, runs the analysis, and writes the charts to `charts/`.

## Requirements

`pandas`, `numpy`, `seaborn`, `matplotlib`. The notebook sets `np.random.seed(42)` for reproducibility.

## Data note

The dataset is **SIMULATED** with `np.random.seed(42)`. It contains **no real customers or transactions**. See `data_note.md` for the full generation method and assumptions. All figures come from this simulated dataset and should be validated with real data before acting.

## Charts (6)

1. `charts/01_monthly_revenue.png` — Monthly revenue line with 3-month rolling average
2. `charts/02_revenue_by_category.png` — Revenue by category (bar)
3. `charts/03_category_quarter_heatmap.png` — Revenue by category × quarter (heatmap)
4. `charts/04_pareto_curve.png` — Pareto curve: cumulative revenue vs % of customers (80% line)
5. `charts/05_revenue_by_segment.png` — Revenue by customer segment (bar)
6. `charts/06_churn_by_segment.png` — Churn rate by customer segment (bar)
