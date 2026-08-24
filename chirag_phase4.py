import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style='whitegrid')
plt.rcParams.update({'figure.max_open_warning': 0})

# 1. PROJECT STRUCTURE
dirs = [
    'data/raw', 'data/processed', 'notebooks', 'src', 'models',
    'outputs/figures', 'outputs/metrics', 'outputs/predictions',
    'dashboard', 'presentation', 'docs', 'day1/chirag'
]
for d in dirs:
    os.makedirs(d, exist_ok=True)

src_files = ['preprocessing.py', 'features.py', 'evaluation.py', 'train.py', 'predict.py']
for f in src_files:
    with open(f'src/{f}', 'w') as file:
        file.write(f'# {f} stub\n')

print('Project structure created.')

# 2. EVALUATION METRIC
def metric_mae(y_true, y_pred):
    return np.mean(np.abs(y_true - y_pred))

def metric_rmse(y_true, y_pred):
    return np.sqrt(np.mean((y_true - y_pred)**2))

def metric_rmspe(y_true, y_pred):
    # Ignore zero-sales observations for RMSPE calculation to avoid division by zero
    mask = y_true != 0
    if mask.sum() == 0: return 0.0
    y_t = y_true[mask]
    y_p = y_pred[mask]
    return np.sqrt(np.mean(((y_t - y_p) / y_t)**2)) * 100

print('Loading data for validation...')
train = pd.read_csv('data/train.csv', low_memory=False)
train['Date'] = pd.to_datetime(train['Date'])

# 3. VALIDATION
max_date = train['Date'].max()
val_start = max_date - pd.Timedelta(days=41) # Last 6 weeks

train_period = train[train['Date'] < val_start].copy()
valid_period = train[train['Date'] >= val_start].copy()

print(f'Train period: {train_period["Date"].min().date()} to {train_period["Date"].max().date()}')
print(f'Validation period: {valid_period["Date"].min().date()} to {valid_period["Date"].max().date()}')

y_val = valid_period['Sales'].values

# 4. BASELINE 1: Overall Mean
overall_mean = train_period['Sales'].mean()
valid_period['B1_Pred'] = overall_mean
b1_rmspe = metric_rmspe(y_val, valid_period['B1_Pred'].values)
b1_mae = metric_mae(y_val, valid_period['B1_Pred'].values)
b1_rmse = metric_rmse(y_val, valid_period['B1_Pred'].values)

# 5. BASELINE 2: Store Mean
store_means = train_period.groupby('Store')['Sales'].mean().reset_index()
store_means.rename(columns={'Sales': 'B2_Pred'}, inplace=True)
valid_period = valid_period.merge(store_means, on='Store', how='left')
# Fallback to overall_mean if a store is entirely unseen
valid_period['B2_Pred'] = valid_period['B2_Pred'].fillna(overall_mean)
b2_rmspe = metric_rmspe(y_val, valid_period['B2_Pred'].values)
b2_mae = metric_mae(y_val, valid_period['B2_Pred'].values)
b2_rmse = metric_rmse(y_val, valid_period['B2_Pred'].values)

# 6. BASELINE 3: Store + DayOfWeek Mean
store_dow_means = train_period.groupby(['Store', 'DayOfWeek'])['Sales'].mean().reset_index()
store_dow_means.rename(columns={'Sales': 'B3_Pred'}, inplace=True)
valid_period = valid_period.merge(store_dow_means, on=['Store', 'DayOfWeek'], how='left')
# Fallback to store mean, then overall mean
valid_period['B3_Pred'] = valid_period['B3_Pred'].fillna(valid_period['B2_Pred']).fillna(overall_mean)
b3_rmspe = metric_rmspe(y_val, valid_period['B3_Pred'].values)
b3_mae = metric_mae(y_val, valid_period['B3_Pred'].values)
b3_rmse = metric_rmse(y_val, valid_period['B3_Pred'].values)

# 7. BASELINE COMPARISON
comparison = pd.DataFrame({
    'Model': ['Overall Mean', 'Store Mean', 'Store + DayOfWeek Mean'],
    'RMSPE': [b1_rmspe, b2_rmspe, b3_rmspe],
    'MAE': [b1_mae, b2_mae, b3_mae],
    'RMSE': [b1_rmse, b2_rmse, b3_rmse]
})

comparison.to_csv('day1/baseline_comparison.csv', index=False)
print('Baselines calculated.')

plt.figure(figsize=(10, 6))
sns.barplot(data=comparison, x='Model', y='RMSPE')
plt.title('Baseline Comparison (RMSPE %)')
plt.ylabel('RMSPE (%)')
for i, v in enumerate(comparison['RMSPE']):
    plt.text(i, v + 2, f'{v:.2f}%', ha='center', fontweight='bold')
plt.savefig('day1/baseline_comparison.png')
plt.close()

# 8. CUSTOMER FEATURE DECISION
with open('day1/chirag/customer_feature_decision.md', 'w', encoding='utf-8') as f:
    f.write("# Customer Feature Decision\n\n")
    f.write("**Decision:** DO NOT USE `Customers` feature in final models.\n\n")
    f.write("**Reasoning:** The `Customers` feature is present in `train.csv` but entirely missing in `test.csv`. In a real-world production forecasting scenario, we do not know how many customers will walk into the store tomorrow before the day actually happens. Using it would cause model failure during inference.\n")
    f.write("\n**Exploratory Status:** It may be used for Exploratory Data Analysis (EDA) to understand foot-traffic trends, but it must be dropped from the primary feature pipeline.\n")

# 9. INITIAL MODEL ROADMAP
with open('day1/chirag/modeling_roadmap.md', 'w', encoding='utf-8') as f:
    f.write("# Initial Modeling Roadmap\n\n")
    f.write("## Candidate Models\n")
    f.write("- **Baseline:** Store + DayOfWeek historical mean.\n")
    f.write("- **Linear Regression:** Good for capturing basic trend, requires heavy feature engineering (e.g. one-hot encoding).\n")
    f.write("- **Random Forest:** Handles non-linear relationships well, resistant to outliers.\n")
    f.write("- **XGBoost:** Powerful gradient boosting, highly competitive for tabular forecasting.\n")
    f.write("- **LightGBM / CatBoost:** Efficient tree models that handle categorical variables extremely well.\n\n")
    f.write("## Potential Advanced Methods\n")
    f.write("- **Time-Series Models (ARIMA, Prophet):** Useful for univariate store-level forecasting, but hard to scale globally across 1,115 stores.\n")
    f.write("- **Ensemble Methods:** Blending XGBoost, LightGBM, and Deep Learning (Embeddings) to minimize RMSPE.\n\n")
    f.write("> **Note:** Hyperparameter tuning will not be executed on Day 1. The focus is on robust feature engineering and validation.\n")

# 10. FEATURE ROADMAP
with open('day1/chirag/feature_roadmap.md', 'w', encoding='utf-8') as f:
    f.write("# Feature Roadmap\n\n")
    f.write("## Store Features [SAFE]\n")
    f.write("- Store ID (Categorical)\n- StoreType (Categorical)\n- Assortment (Categorical)\n\n")
    f.write("## Calendar Features [SAFE]\n")
    f.write("- DayOfWeek, Day, Month, Year\n- WeekOfYear, Quarter\n- IsWeekend\n\n")
    f.write("## Promotion Features [SAFE]\n")
    f.write("- Promo (Active/Inactive)\n- Promo2 (Active/Inactive)\n- Promo2 duration (Weeks/Months since start)\n\n")
    f.write("## Holiday Features [SAFE]\n")
    f.write("- StateHoliday\n- SchoolHoliday\n- Days until next holiday (REQUIRES VALIDATION)\n\n")
    f.write("## Competition Features [SAFE]\n")
    f.write("- CompetitionDistance\n- Competition duration (Months since opened)\n\n")
    f.write("## Historical / Lag Features [POTENTIAL LEAKAGE]\n")
    f.write("- Lag 7, 14, 21, 28 (MUST be grouped by store)\n- Rolling Means 7, 14, 28 (MUST be grouped by store and shifted)\n- **WARNING:** Do not use centered rolling means. Do not use future sales.\n")

# 11. PM PROJECT PLAN
with open('day1/chirag/project_plan.md', 'w', encoding='utf-8') as f:
    f.write("# Day 2-5 Project Roadmap\n\n")
    f.write("### DAY 2: Feature Engineering & Deeper EDA\n")
    f.write("- Construct the final modeling dataset.\n- Safely generate lags, rolling statistics, and calendar features without leakage.\n- Handle all missing value imputations.\n\n")
    f.write("### DAY 3: Model Development & Comparison\n")
    f.write("- Train XGBoost, Random Forest, and LightGBM.\n- Compare against the Store+DayOfWeek baseline.\n- Evaluate on the 6-week validation set using RMSPE.\n\n")
    f.write("### DAY 4: Final Model Tuning & Explainability\n")
    f.write("- Hyperparameter tuning of the best model.\n- SHAP value analysis for feature importance.\n- Error analysis on worst-performing stores.\n\n")
    f.write("### DAY 5: Integration & Delivery\n")
    f.write("- Generate predictions for test.csv.\n- Build the final dashboard.\n- Assemble stakeholder presentation.\n- QA and project handoff.\n")

# 12. DAY-1 EXECUTIVE SUMMARY
with open('day1/day1_executive_summary.md', 'w', encoding='utf-8') as f:
    f.write("# Day 1 Executive Summary\n\n")
    f.write("## Business Problem\n")
    f.write("Rossmann requires highly accurate, store-level 6-week daily sales forecasts to optimize inventory, workforce staffing, and supply chain logistics across its 1,115 stores.\n\n")
    f.write("## Data Findings (Hemanth)\n")
    f.write("- 0-sales days are almost entirely driven by closed stores (Sundays/Holidays). Overriding predictions with 0 when `Open=0` is required.\n")
    f.write("- Promotions yield massive sales uplift.\n")
    f.write("- StoreType 'b' outperforms all other formats significantly.\n\n")
    f.write("## Temporal Findings (Lagnajita)\n")
    f.write("- Weekly seasonality dominates: Mondays peak, slowly decaying through the week.\n")
    f.write("- Massive yearly seasonality spikes in December.\n")
    f.write("- Autocorrelation is extremely strong at exactly 1, 2, 3, and 4 weeks prior.\n\n")
    f.write("## Business Findings (Gopi)\n")
    f.write("- Supply Chain and Store Managers are the primary beneficiaries of this model. Preventing understaffing on Mondays and stockouts during promos are top priorities.\n\n")
    f.write("## Baseline Results\n")
    f.write(f"- Baseline 1 (Overall Mean): RMSPE = {b1_rmspe:.2f}%\n")
    f.write(f"- Baseline 2 (Store Mean): RMSPE = {b2_rmspe:.2f}%\n")
    f.write(f"- Baseline 3 (Store + DayOfWeek Mean): RMSPE = {b3_rmspe:.2f}% (Best)\n\n")
    f.write("## Constraints & Risks\n")
    f.write("- `Customers` feature cannot be used (unavailable in test).\n")
    f.write("- Leakage risk: Improper generation of rolling averages that peek into the future.\n\n")
    f.write("## Next Steps\n")
    f.write("Move to Day 2: Implement robust, leak-free feature engineering (Lags, Holiday Proximity) and begin training gradient boosting models against the 6-week validation set.\n")

print("Chirag Phase 4 completed successfully.")
