# Business Brief: Customer Churn / Sales Trend Analysis

**Purpose**
Analyse 24 months of simulated e-commerce sales (5,000 orders, 745 customers) to identify revenue trends, top categories, and the most valuable customers, and recommend actions supported by the numbers.

**Data note**
The dataset is simulated (generated with np.random.seed(42)); it contains no real customers or transactions.

**Key findings**
- Total revenue over 24 months was **$676,310.30** from 5,000 orders and 745 customers.
- Revenue peaks in Nov-Dec each year: the strongest month was **Dec 2023 ($46,129.14)** and the weakest was **Feb 2024 ($22,798.51)**. Year-over-year revenue was roughly flat (**2023: $341,901.95 vs 2024: $334,408.35, -2.2%**).
- **Electronics** is the best category at **$288,394.57 (42.6% of revenue)**; **Books** is the weakest at **$35,888.12 (5.3%)**. **Clothing** was the fastest-growing category (**+7.8%** YoY).
- Customer value is concentrated: the top **36% of customers (268 of 745)** generate **80% of revenue**.
- Overall churn (no order in the last 90 days) is **54.0%**. Churn is concentrated in low-value customers: **Low 66.9%**, **Medium 40.4%**, **High value 11.2%**. Active customers also spend more per order (AOV **$127.68** vs churned **$112.00**).

**Recommendations**
1. Finding: Electronics = 42.6% of revenue -> Action: Expand the Electronics assortment and run targeted promotions -> Benefit: Grow the category driving nearly half of revenue.
2. Finding: Nov-Dec peak ($46,129.14 in Dec 2023) vs Feb trough ($22,798.51) -> Action: Build pre-holiday inventory and launch Nov-Dec marketing campaigns -> Benefit: Maximize the seasonal revenue spike.
3. Finding: Top 36% of customers generate 80% of revenue -> Action: Launch a loyalty/VIP program for high-value customers -> Benefit: Protect and grow the segment producing most revenue.
4. Finding: Low-value churn is 66.9% vs 11.2% for high-value -> Action: Win-back offers for lapsed low/medium customers, proactive service for high-value -> Benefit: Reduce overall churn (54.0%) and stabilize revenue.
5. Finding: Active AOV $127.68 vs churned AOV $112.00 -> Action: Upsell/cross-sell to raise active-customer AOV -> Benefit: Increase revenue per active order.

**Caveats**
Data is simulated; patterns were built in by design. The churn definition (no order in the last 90 days) is a simplification. Validate with real data before acting.
