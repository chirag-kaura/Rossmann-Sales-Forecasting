# Validation Strategy

## 1. Chronological Split
- **Do NOT use random train_test_split.** Random splitting ignores the temporal sequence and allows the model to 'peek' into the future, causing massive data leakage.
- **Training Period:** 2013-01-01 to 2015-06-19
- **Validation Period:** 2015-06-20 to 2015-07-31 (Last 6 weeks)
- **Why it simulates real forecasting:** Rossmann typically wants 6-week ahead forecasts. We evaluate on the most recent contiguous 6-week block available to mirror production.

## 2. Feature Generation Constraints
- Only historical data up to `t-1` can be used to generate features for `t`.
- All lag and rolling features must be grouped by `Store`.
