# Rossmann Sales Forecasting — Day 1 Report

## 1. Executive Summary
Day 1 successfully established the data foundation. We audited 1M+ rows, validated 6-week temporal boundaries, proved that promotions and Day-of-Week are highly associated with sales, and set a strong baseline (RMSPE 44.60%).

## 2. Dataset Overview
- **Train:** 1,017,209 rows, 9 columns. Contains `Sales` and `Customers`.
- **Test:** 41,088 rows, 8 columns. Missing `Customers`.
- **Store:** 1,115 rows. Metadata for all stores.

## 3. Data Quality
- Merging Train+Store yielded no data loss.
- Promo2 structural missingness corresponds perfectly to Promo2=0.
- No unexpected full duplicate rows.

## 4. EDA Findings
- **Zero Sales:** Exclusively tied to `Open=0` (Store closures).
- **Promotions:** `Promo=1` is heavily associated with sales uplift.
- **Store Types:** StoreType `b` dominates in average volume.

## 5. Time-Series Findings
- **Seasonality:** Weekly (Mondays peak) and Yearly (December spikes).
- **Autocorrelation:** Lags of 7, 14, 21, 28 days are highly correlated with current sales.
- **Validation Split:** Chronological split (last 6 weeks) is strictly required to prevent future data leakage.

## 6. Business Findings
- Supply chain and staffing must align with the Monday rush and Promotional periods.
- Store closures dictate 0 revenue; forecasting models must reflect this operational reality.

## 7. Key Hypotheses
- H1: Promotions affect sales (Supported).
- H2: Weekday affects sales (Supported).
- H5: Competition affects sales (Inconclusive - weak linear correlation).

## 8. Baseline Results
- **Baseline 1 (Overall Mean):** 69.32%
- **Baseline 2 (Store Mean):** 58.07%
- **Baseline 3 (Store + DoW Mean):** 44.60% (Best)

## 9. Modeling Strategy
Tree-based models (XGBoost, Random Forest, LightGBM) will be the primary candidates due to their ability to capture non-linear relationships like Competition Distance and categorical intercepts (Store ID).

## 10. Data Leakage Risks
- Do not use `Customers`.
- Do not use random `train_test_split`.
- Do not use centered rolling means. All rolling/lag features must use strictly historical data up to `t-1`.

## 11. Business Constraints
- Target is highly right-skewed; models may need log transformation of `Sales` to optimize RMSPE.
- Inter-store variance is massive.

## 12. Key Insights
- The majority of variation is captured simply by knowing the Store and the Day of the Week.

## 13. Open Questions
- Does CompetitionDistance have a threshold effect rather than a linear one?
- How do consecutive holidays interact?

## 14. Day 2 Plan
Feature engineering (safe lags, holiday proximity), followed by XGBoost training and tuning.
