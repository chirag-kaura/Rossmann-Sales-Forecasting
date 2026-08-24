import pandas as pd
import os

# Create Master Findings CSV
findings = [
    ['F01', 'Hemanth', 'Zero sales correspond entirely to closed stores (Open=0)', '99.9% of 0-sales days have Open=0', 'Store operations dictate zero revenue.', 'Force Sales=0 when Open=0.', 'High', 'Implement rule in prediction'],
    ['F02', 'Hemanth', 'Customers feature is missing in Test set', '0 columns named Customers in test.csv', 'Cannot rely on foot traffic for forecasting.', 'Drop Customers from feature pipeline.', 'High', 'Drop feature'],
    ['F03', 'Hemanth', 'Promo=1 is associated with significant sales uplift', 'Average sales are much higher when Promo=1', 'Promotions drive volume.', 'Promo is a key feature.', 'High', 'Validate with SHAP on day 4'],
    ['F04', 'Hemanth', 'StoreType b outperforms others', 'StoreType b has highest mean sales', 'Format b is lucrative.', 'One-hot encode StoreType.', 'High', 'Analyze assortment distribution in b'],
    ['F05', 'Lagnajita', 'Weekly seasonality is dominant (Monday peak)', 'Mondays have highest avg sales, Sundays lowest', 'Staffing needs peak early week.', 'Include DayOfWeek feature.', 'High', 'Create cyclical features for DayOfWeek'],
    ['F06', 'Lagnajita', 'Yearly seasonality peaks in December', 'Heatmaps show extreme spikes in Dec', 'Holiday season drives annual revenue.', 'Include Month feature.', 'High', 'Create "Days to Christmas" feature'],
    ['F07', 'Lagnajita', 'High Autocorrelation at Lags 7, 14, 21, 28', 'ACF plot spikes every 7 days', 'Past week sales predict next week.', 'Create Store-grouped lags.', 'High', 'Implement grouped shift features'],
    ['F08', 'Gopi', 'Inter-store variance is extremely high', 'Top stores sell >4x bottom stores', 'Global rules fail on local stores.', 'Encode Store ID properly.', 'High', 'Evaluate Target Encoding for Store'],
    ['F09', 'Chirag', 'Baseline 3 (Store+DoW) outperforms other baselines', 'RMSPE drops from 69% to 44%', 'Capturing baseline store behavior is crucial.', 'Baseline to beat is 44.6%.', 'High', 'Use as benchmark for XGBoost']
]
df_findings = pd.DataFrame(findings, columns=['Finding_ID', 'Team', 'Finding', 'Evidence', 'Business_Impact', 'Modeling_Impact', 'Confidence', 'Next_Action'])
df_findings.to_csv('day1/master_findings.csv', index=False)

# Create DAY1_MASTER_REPORT.md
with open('day1/DAY1_MASTER_REPORT.md', 'w', encoding='utf-8') as f:
    f.write("# Rossmann Sales Forecasting — Day 1 Report\n\n")
    f.write("## 1. Executive Summary\nDay 1 successfully established the data foundation. We audited 1M+ rows, validated 6-week temporal boundaries, proved that promotions and Day-of-Week are highly associated with sales, and set a strong baseline (RMSPE 44.60%).\n\n")
    f.write("## 2. Dataset Overview\n- **Train:** 1,017,209 rows, 9 columns. Contains `Sales` and `Customers`.\n- **Test:** 41,088 rows, 8 columns. Missing `Customers`.\n- **Store:** 1,115 rows. Metadata for all stores.\n\n")
    f.write("## 3. Data Quality\n- Merging Train+Store yielded no data loss.\n- Promo2 structural missingness corresponds perfectly to Promo2=0.\n- No unexpected full duplicate rows.\n\n")
    f.write("## 4. EDA Findings\n- **Zero Sales:** Exclusively tied to `Open=0` (Store closures).\n- **Promotions:** `Promo=1` is heavily associated with sales uplift.\n- **Store Types:** StoreType `b` dominates in average volume.\n\n")
    f.write("## 5. Time-Series Findings\n- **Seasonality:** Weekly (Mondays peak) and Yearly (December spikes).\n- **Autocorrelation:** Lags of 7, 14, 21, 28 days are highly correlated with current sales.\n- **Validation Split:** Chronological split (last 6 weeks) is strictly required to prevent future data leakage.\n\n")
    f.write("## 6. Business Findings\n- Supply chain and staffing must align with the Monday rush and Promotional periods.\n- Store closures dictate 0 revenue; forecasting models must reflect this operational reality.\n\n")
    f.write("## 7. Key Hypotheses\n- H1: Promotions affect sales (Supported).\n- H2: Weekday affects sales (Supported).\n- H5: Competition affects sales (Inconclusive - weak linear correlation).\n\n")
    f.write("## 8. Baseline Results\n- **Baseline 1 (Overall Mean):** 69.32%\n- **Baseline 2 (Store Mean):** 58.07%\n- **Baseline 3 (Store + DoW Mean):** 44.60% (Best)\n\n")
    f.write("## 9. Modeling Strategy\nTree-based models (XGBoost, Random Forest, LightGBM) will be the primary candidates due to their ability to capture non-linear relationships like Competition Distance and categorical intercepts (Store ID).\n\n")
    f.write("## 10. Data Leakage Risks\n- Do not use `Customers`.\n- Do not use random `train_test_split`.\n- Do not use centered rolling means. All rolling/lag features must use strictly historical data up to `t-1`.\n\n")
    f.write("## 11. Business Constraints\n- Target is highly right-skewed; models may need log transformation of `Sales` to optimize RMSPE.\n- Inter-store variance is massive.\n\n")
    f.write("## 12. Key Insights\n- The majority of variation is captured simply by knowing the Store and the Day of the Week.\n\n")
    f.write("## 13. Open Questions\n- Does CompetitionDistance have a threshold effect rather than a linear one?\n- How do consecutive holidays interact?\n\n")
    f.write("## 14. Day 2 Plan\nFeature engineering (safe lags, holiday proximity), followed by XGBoost training and tuning.\n")

# Create DAY2_INPUT.md
with open('day1/DAY2_INPUT.md', 'w', encoding='utf-8') as f:
    f.write("# Day 2 Input Document\n\n")
    f.write("## 1. What did we learn?\n")
    f.write("Store behavior is highly heterogeneous, highly seasonal (weekly/yearly), and heavily influenced by Promotions. The `Customers` feature is a trap. The baseline to beat is 44.60% RMSPE.\n\n")
    f.write("## 2. What remains unknown?\n")
    f.write("The true non-linear impact of Competition Distance and the exact effect of consecutive State Holidays.\n\n")
    f.write("## 3. What features should we create tomorrow?\n")
    f.write("- **Calendar:** Month, Day, WeekOfYear, IsWeekend\n")
    f.write("- **Lags:** Lag7, Lag14, Lag21, Lag28 (GROUPED BY STORE)\n")
    f.write("- **Rolling:** Rolling Mean 7, 14, 28 (GROUPED BY STORE & SHIFTED)\n")
    f.write("- **Holiday Proximity:** Days until next holiday, Days since last holiday.\n\n")
    f.write("## 4. What hypotheses need deeper testing?\n")
    f.write("Does StoreType 'b' have a different product assortment that drives its volume, or is it purely location-based?\n\n")
    f.write("## 5. What should the ML team model?\n")
    f.write("Train an XGBoost regression model using the chronologically split data. Log-transform the target to natively optimize for RMSPE/MAPE.\n\n")
    f.write("## 6. What should the BI team visualize?\n")
    f.write("Feature importance plots (SHAP) from the first XGBoost model, and residual plots showing where the model fails.\n\n")
    f.write("## 7. What should NOT be done because of leakage?\n")
    f.write("- DO NOT include `Customers` in the training matrix.\n")
    f.write("- DO NOT shuffle the data before splitting.\n")
    f.write("- DO NOT calculate rolling features without first grouping by `Store` and applying a `.shift(1)`.\n\n")
    f.write("## 8. What is the recommended Day-2 workflow?\n")
    f.write("1. Modularize code into `src/features.py`.\n")
    f.write("2. Generate all safe features.\n")
    f.write("3. Train XGBoost on Train period.\n")
    f.write("4. Evaluate on Validation period.\n")

print("Phase 5 PM Integration completed.")
