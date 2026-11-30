# Summary of Findings — Titanic EDA

This exploratory analysis of the Titanic passenger dataset (891 rows) identifies three groups associated with a higher survival rate. All figures are computed from the cleaned dataset; the relationships described are associations, not causal claims.

**Finding 1 — Sex was strongly associated with survival.** Female passengers survived at 74.20% (233 of 314), versus 18.89% for male passengers (109 of 577).

**Finding 2 — Passenger class was associated with survival.** First-class passengers survived at 62.96% (136 of 216), compared with 24.24% for third-class passengers (119 of 491).

**Finding 3 — Younger age was associated with survival.** Children aged 0–12 survived at 57.97% (40 of 69), while passengers aged 60 and over survived at 26.92% (7 of 26).

**Cleaning choices.** Age (19.9% missing) was filled with the median within each Pclass × Sex group; Embarked (2 missing) was filled with its mode, Southampton; Cabin (77.1% missing) was converted into a HasCabin flag rather than dropped; no duplicate rows were found, so none were removed. Correlation is not causation.
