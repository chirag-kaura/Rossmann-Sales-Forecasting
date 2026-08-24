# Hemanth Findings

## Finding 1: 'Customers' feature is missing in Test
- **Evidence:** `Customers` exists in train (0% missing) but not in test.
- **Business implication:** We cannot rely on customer counts for future forecasting.
- **Modeling implication:** Must drop or not use `Customers` as an input feature for the final model.

## Finding 2: Zero Sales strictly correspond to Store Closures
- **Evidence:** Out of 172871 zero-sales records, 172817 have Open=0. Only 54 instances of zero sales when Open=1.
- **Business implication:** Store operation times dictate 0 sales days.
- **Modeling implication:** Predict `Sales=0` explicitly when `Open=0`.

## Finding 3: Promotion Uplift is Significant
- **Evidence:** Promo=1 avg sales (8228.28) vs Promo=0 (5929.41), an association uplift of 38.77%.
- **Business implication:** Promotions strongly associate with increased revenue.
- **Modeling implication:** `Promo` is a highly predictive feature.

## Finding 4: Sales vary greatly by StoreType
- **Evidence:** StoreType 'b' has highest avg sales (10231.41), while 'a' is lower (6925.17).
- **Business implication:** Different store layouts/types generate different volumes.
- **Modeling implication:** `StoreType` should be one-hot encoded or targeted encoded.

## Finding 5: Monday is the busiest day
- **Evidence:** DayOfWeek=1 has the highest average sales, dropping steadily through the week.
- **Business implication:** Restocking and staffing should be higher early in the week.
- **Modeling implication:** `DayOfWeek` is an essential cyclic/categorical feature.

## Finding 6: Missing structural metadata
- **Evidence:** Promo2Since information is missing for exactly 508031 records, which is when Promo2=0.
- **Business implication:** Stores without continuous promotions correctly have no start date.
- **Modeling implication:** Do not impute with mean; impute with 0 or a separate category.

## Finding 7: Missing Competition Distance
- **Evidence:** CompetitionDistance is missing for 2642 records.
- **Business implication:** Some stores have no recorded competitors.
- **Modeling implication:** Consider imputing with an arbitrarily large number (e.g., 99999).

## Finding 8: Weak Linear Correlation with Competition Distance
- **Evidence:** Correlation between Sales and CompetitionDistance is -0.0364.
- **Business implication:** Being further from competition doesn't strictly guarantee linearly higher sales.
- **Modeling implication:** Non-linear models like trees will capture this better than linear regression.

## Finding 9: High variance across stores
- **Evidence:** Top store avg sales are much higher than bottom store avg sales.
- **Business implication:** Blanket forecasts across all stores will perform poorly.
- **Modeling implication:** Store ID should be a key feature, or build store-level models.

## Finding 10: Right-skewed Sales Distribution
- **Evidence:** Sales skewness is 1.59.
- **Business implication:** Handful of very high sales days stretch the average.
- **Modeling implication:** Consider log-transforming Sales for certain models (like Linear Regression) to optimize RMSE/RMSPE.
