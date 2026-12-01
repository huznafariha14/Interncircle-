# Takeaways — Data Visualization with Matplotlib & Seaborn (Titanic)

One-line takeaway per chart, with real numbers computed from the data. All wording is careful and associative ("was associated with"), never causal.

| # | Chart file | Takeaway |
|---|------------|----------|
| 1 | `charts/01_age_histogram.png` | The median passenger age is 26 years (mean 29.11), and most travellers are young adults, with a right tail of older passengers. |
| 2 | `charts/02_fare_histogram.png` | Fares are strongly right-skewed (skew 4.79): the median fare is £14.45 while the mean is £32.20, pulled up by a few high fares up to £512.33, so a log x-axis is used. |
| 3 | `charts/03_age_box_by_pclass.png` | Median age rises with class: 1st class 38 years, 2nd class 30 years, 3rd class 25 years, so older passengers were associated with higher class. |
| 4 | `charts/04_fare_box_by_pclass.png` | Median fare differs sharply by class: 1st class £60.29, 2nd class £14.25, 3rd class £8.05; first-class passengers paid substantially more (log y-scale). |
| 5 | `charts/05_age_vs_fare_scatter.png` | Of 891 passengers, 342 survived (38.38%) and 549 did not; survivors tended to hold higher-fare tickets, though the relationship is not deterministic. |
| 6 | `charts/06_survival_by_sex.png` | Female passengers survived at 74.2% (233 of 314) versus 18.9% for males (109 of 577); being female was strongly associated with survival. |
| 7 | `charts/07_survival_by_pclass_sex.png` | Within every class women survived more often than men: 1st class 96.8% vs 36.9%; 2nd class 92.1% vs 15.7%; 3rd class 50.0% vs 13.5%. |
| 8 | `charts/08_correlation_heatmap.png` | Survival correlates positively with Fare (+0.26) and negatively with Pclass (−0.34); Age (−0.06) is essentially uncorrelated with survival (blue = positive, red = negative, centred at 0). |
| 9 | `charts/09_embarked_count.png` | Most passengers embarked at Southampton (646), versus Cherbourg (168) and Queenstown (77). |
| 10 | `charts/10_age_violin_by_survived.png` | Median age is similar across outcomes (survivors 27 years vs non-survivors 25 years); age alone was weakly associated with survival (correlation −0.06). |

## Three overall insights

1. **Sex was the strongest visible factor:** women survived at 74.2% versus 18.9% for men, and this held within every passenger class.
2. **Passenger class mattered:** 1st-class passengers survived at 62.96% versus 24.24% for 3rd class, and first-class fares (median £60.29) were far higher than third-class (median £8.05).
3. **Age was only weakly associated with survival overall** (correlation −0.06), though children (0–12) survived at 57.97% versus seniors (60+) at 26.92% in the companion EDA.

> Correlation is not causation: these charts describe associations in a single historical dataset of 891 passengers; they do not establish that sex, class, or age caused survival.
