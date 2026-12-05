# Summary — First Machine Learning Classifier (Titanic)

A Decision Tree classifier was trained to predict whether a Titanic passenger survived from their class, sex, age, and fare, then tested on unseen data (20% of 714 passengers with complete records).

**Results.** The depth-4 model achieved a test accuracy of **79.72%**, versus a baseline of **59.44%** (always predicting "did not survive", the most common outcome) — an improvement of **20.28 percentage points**. On the 143-passenger test set, the confusion matrix was: 72 true negatives (correctly predicted not to survive), 13 false positives, 16 false negatives, and 42 true positives (correctly predicted to survive). For the "survived" class, precision was **76.4%**, recall **72.4%**, and F1 **74%**.

**Important features.** Sex was the strongest predictor (importance **0.5451**), followed by passenger class (**0.2350**), age (**0.1376**), and fare (**0.0824**). Being female was strongly associated with survival.

**Overfitting.** Test accuracy peaked at **max_depth = 3 (81.12%)**; deeper trees kept raising training accuracy (to ~96.9% at depth 12) while test accuracy fell, showing they memorised noise rather than learning general patterns.

**Limitation.** Only four features were used, 177 rows (~19.9%) with missing age were dropped, and a single train/test split gives a noisy estimate on this small dataset. The model finds associations, not causes.
