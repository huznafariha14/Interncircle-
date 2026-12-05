# Data Note — Customer Churn / Sales Trend Analysis

The dataset used in this project (`sales_data.csv`) is **SIMULATED (generated)**, not public and not real.

**Generation method**
- Created with Python (`numpy` + `pandas`), using `np.random.seed(42)` for full reproducibility.
- 5,000 orders simulated over 24 months (2023-01-01 to 2024-12-31).
- 800 unique customer IDs generated; 745 placed at least one order.
- Columns: order_id, order_date, customer_id, category, product_price, quantity, discount_pct, region, payment_method.
- Categories: Electronics, Clothing, Home & Kitchen, Beauty, Books, Sports.
- Regions: North, South, East, West, Central.
- Payment methods: Credit Card, PayPal, Debit Card, Bank Transfer, Digital Wallet.

**Patterns built in by design**
- Seasonality: higher order volume in November and December.
- Gradual month-over-month growth trend.
- Category differences in base price and typical quantity.
- Pareto-style customer concentration: a small group of customers drives most revenue.
- Churn behaviour: some customers stop ordering (no order in the last 90 days of the data).
- Customer tiers (High / Medium / Low) affect order frequency and average order value.

**Messiness added intentionally (for a meaningful cleaning step)**
- A small number of missing values (20 total) across discount_pct, region, product_price, and quantity.
- 8 exact duplicate rows.

**Revenue formula**
revenue = product_price × quantity × (1 − discount_pct / 100)

**Conclusion**
No real customer data was used at any point. All figures in the analysis are derived from this simulated dataset and should be validated against real data before making business decisions.
