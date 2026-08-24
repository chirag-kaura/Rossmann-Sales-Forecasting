# Day 1 Executive Summary

## Business Problem
Rossmann requires highly accurate, store-level 6-week daily sales forecasts to optimize inventory, workforce staffing, and supply chain logistics across its 1,115 stores.

## Data Findings (Hemanth)
- 0-sales days are almost entirely driven by closed stores (Sundays/Holidays). Overriding predictions with 0 when `Open=0` is required.
- Promotions yield massive sales uplift.
- StoreType 'b' outperforms all other formats significantly.

## Temporal Findings (Lagnajita)
- Weekly seasonality dominates: Mondays peak, slowly decaying through the week.
- Massive yearly seasonality spikes in December.
- Autocorrelation is extremely strong at exactly 1, 2, 3, and 4 weeks prior.

## Business Findings (Gopi)
- Supply Chain and Store Managers are the primary beneficiaries of this model. Preventing understaffing on Mondays and stockouts during promos are top priorities.

## Baseline Results
- Baseline 1 (Overall Mean): RMSPE = 45.78%
- Baseline 2 (Store Mean): RMSPE = 29.16%
- Baseline 3 (Store + DayOfWeek Mean): RMSPE = 22.62% (Best)

## Constraints & Risks
- `Customers` feature cannot be used (unavailable in test).
- Leakage risk: Improper generation of rolling averages that peek into the future.

## Next Steps
Move to Day 2: Implement robust, leak-free feature engineering (Lags, Holiday Proximity) and begin training gradient boosting models against the 6-week validation set.
