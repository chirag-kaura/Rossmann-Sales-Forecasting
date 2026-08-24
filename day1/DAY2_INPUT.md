# Day 2 Input Document

## 1. What did we learn?
Store behavior is highly heterogeneous, highly seasonal (weekly/yearly), and heavily influenced by Promotions. The `Customers` feature is a trap. The baseline to beat is 44.60% RMSPE.

## 2. What remains unknown?
The true non-linear impact of Competition Distance and the exact effect of consecutive State Holidays.

## 3. What features should we create tomorrow?
- **Calendar:** Month, Day, WeekOfYear, IsWeekend
- **Lags:** Lag7, Lag14, Lag21, Lag28 (GROUPED BY STORE)
- **Rolling:** Rolling Mean 7, 14, 28 (GROUPED BY STORE & SHIFTED)
- **Holiday Proximity:** Days until next holiday, Days since last holiday.

## 4. What hypotheses need deeper testing?
Does StoreType 'b' have a different product assortment that drives its volume, or is it purely location-based?

## 5. What should the ML team model?
Train an XGBoost regression model using the chronologically split data. Log-transform the target to natively optimize for RMSPE/MAPE.

## 6. What should the BI team visualize?
Feature importance plots (SHAP) from the first XGBoost model, and residual plots showing where the model fails.

## 7. What should NOT be done because of leakage?
- DO NOT include `Customers` in the training matrix.
- DO NOT shuffle the data before splitting.
- DO NOT calculate rolling features without first grouping by `Store` and applying a `.shift(1)`.

## 8. What is the recommended Day-2 workflow?
1. Modularize code into `src/features.py`.
2. Generate all safe features.
3. Train XGBoost on Train period.
4. Evaluate on Validation period.
