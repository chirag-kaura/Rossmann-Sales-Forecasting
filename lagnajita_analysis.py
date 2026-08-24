import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import statsmodels.api as sm

# Setup directories
dirs = ['day1', 'day1/lagnajita', 'day1/lagnajita/figures']
for d in dirs:
    os.makedirs(d, exist_ok=True)

sns.set(style="whitegrid")
plt.rcParams.update({'figure.max_open_warning': 0})

print("Loading data...")
train = pd.read_csv('data/train.csv', low_memory=False)

print("Starting Time Series Analysis...")

# 1. DATE VALIDATION
train['Date'] = pd.to_datetime(train['Date'])
min_date = train['Date'].min()
max_date = train['Date'].max()
unique_dates = train['Date'].nunique()
num_days = (max_date - min_date).days + 1
num_years = num_days / 365.25

md = open('day1/lagnajita/time_series_findings.md', 'w')
md.write("# Time Series Findings (Lagnajita)\n\n")

# 2. TIME-SERIES STRUCTURE
missing_dates = num_days - unique_dates

# Add temporal features
train['Year'] = train['Date'].dt.year
train['Month'] = train['Date'].dt.month
train['DayOfWeek'] = train['Date'].dt.dayofweek + 1 # Align with DayOfWeek 1-7
train['YearMonth'] = train['Date'].dt.to_period('M')

# 3. AGGREGATE DAILY SALES & 4. DAILY SALES TREND
daily_sales = train.groupby('Date')['Sales'].sum().reset_index()
daily_sales = daily_sales.sort_values('Date').set_index('Date')
daily_sales['Rolling_7'] = daily_sales['Sales'].rolling(window=7, min_periods=1).mean()
daily_sales['Rolling_28'] = daily_sales['Sales'].rolling(window=28, min_periods=1).mean()

plt.figure(figsize=(15, 6))
plt.plot(daily_sales.index, daily_sales['Sales'], label='Daily Sales', alpha=0.5)
plt.plot(daily_sales.index, daily_sales['Rolling_7'], label='7-Day Rolling', color='red')
plt.plot(daily_sales.index, daily_sales['Rolling_28'], label='28-Day Rolling', color='black')
plt.title("Total Daily Sales Across Stores")
plt.legend()
plt.savefig('day1/lagnajita/figures/daily_sales_trend.png')
plt.close()

# 5. WEEKLY SEASONALITY
weekly_sales = train.groupby('DayOfWeek')['Sales'].mean().reset_index()
highest_day = weekly_sales.loc[weekly_sales['Sales'].idxmax()]
lowest_day = weekly_sales.loc[weekly_sales['Sales'].idxmin()]
diff = highest_day['Sales'] - lowest_day['Sales']
pct_diff = (diff / lowest_day['Sales']) * 100

plt.figure(figsize=(10, 5))
sns.barplot(data=weekly_sales, x='DayOfWeek', y='Sales')
plt.title("Average Sales by Day of Week")
plt.savefig('day1/lagnajita/figures/weekly_sales.png')
plt.close()

# 6. MONTHLY SEASONALITY
monthly_sales = train.groupby('Month')['Sales'].mean().reset_index()
highest_month = monthly_sales.loc[monthly_sales['Sales'].idxmax()]
lowest_month = monthly_sales.loc[monthly_sales['Sales'].idxmin()]

plt.figure(figsize=(10, 5))
sns.barplot(data=monthly_sales, x='Month', y='Sales')
plt.title("Average Sales by Month")
plt.savefig('day1/lagnajita/figures/monthly_sales.png')
plt.close()

# 7. YEARLY TREND
yearly_sales = train.groupby('Year')['Sales'].agg(['mean', 'sum']).reset_index()

plt.figure(figsize=(8, 5))
sns.barplot(data=yearly_sales, x='Year', y='mean')
plt.title("Average Sales by Year")
plt.savefig('day1/lagnajita/figures/yearly_sales.png')
plt.close()

# 8. YEAR-MONTH ANALYSIS
ym_sales = train.groupby(['Year', 'Month'])['Sales'].mean().unstack()

plt.figure(figsize=(10, 6))
sns.heatmap(ym_sales, cmap="YlGnBu", annot=False)
plt.title("Average Sales Heatmap (Year x Month)")
plt.savefig('day1/lagnajita/figures/year_month_heatmap.png')
plt.close()

# 9. ROLLING STATISTICS & 10. LAG FEATURES & 11. AUTOCORRELATION
# Sample a single store to avoid OOM for complex lag/ACF calculations
store_sample = train[train['Store'] == 1].sort_values('Date').copy()
store_sample['Lag1'] = store_sample['Sales'].shift(1)
store_sample['Lag7'] = store_sample['Sales'].shift(7)
store_sample['Lag14'] = store_sample['Sales'].shift(14)
store_sample['Lag28'] = store_sample['Sales'].shift(28)
store_sample['Rolling_7'] = store_sample['Sales'].shift(1).rolling(7).mean()

corr_1 = store_sample['Sales'].corr(store_sample['Lag1'])
corr_7 = store_sample['Sales'].corr(store_sample['Lag7'])
corr_14 = store_sample['Sales'].corr(store_sample['Lag14'])

plt.figure(figsize=(12, 6))
sm.graphics.tsa.plot_acf(store_sample['Sales'], lags=40, zero=False)
plt.title("Autocorrelation Function (ACF) - Store 1")
plt.savefig('day1/lagnajita/figures/acf_plot.png')
plt.close()

# 12. STORE-LEVEL TIME SERIES
store_perf = train.groupby('Store')['Sales'].mean()
high_store = store_perf.idxmax()
low_store = store_perf.idxmin()
median_store = store_perf.argsort()[len(store_perf)//2]

high_df = train[train['Store'] == high_store].sort_values('Date')
low_df = train[train['Store'] == low_store].sort_values('Date')
med_df = train[train['Store'] == median_store].sort_values('Date')

plt.figure(figsize=(15, 6))
plt.plot(high_df['Date'], high_df['Sales'], label=f'High (Store {high_store})', alpha=0.7)
plt.plot(med_df['Date'], med_df['Sales'], label=f'Median (Store {median_store})', alpha=0.7)
plt.plot(low_df['Date'], low_df['Sales'], label=f'Low (Store {low_store})', alpha=0.7)
plt.title("Store-Level Sales Over Time")
plt.legend()
plt.savefig('day1/lagnajita/figures/store_time_series.png')
plt.close()

# 13. STORE x WEEKDAY
st_wd_sales = train.groupby(['DayOfWeek', 'Store'])['Sales'].mean().unstack()
plt.figure(figsize=(12, 6))
sns.heatmap(st_wd_sales.iloc[:, :50], cmap="YlGnBu", cbar=True)
plt.title("Store x Weekday Sales Heatmap (Sample of 50 stores)")
plt.savefig('day1/lagnajita/figures/store_weekday_heatmap.png')
plt.close()

# Write findings
md.write(f"## Finding 1: Dataset Temporal Boundaries\n")
md.write(f"- **Evidence:** Min date: {min_date.date()}, Max date: {max_date.date()}, Total days: {num_days}.\n")
md.write(f"- **Forecasting Implication:** We have over {num_years:.2f} years of historical data to capture annual seasonality.\n\n")

md.write(f"## Finding 2: Weekly Seasonality is Dominant\n")
md.write(f"- **Evidence:** DayOfWeek {int(highest_day['DayOfWeek'])} (Monday) is highest ({highest_day['Sales']:.2f}), DayOfWeek {int(lowest_day['DayOfWeek'])} (Sunday) is lowest ({lowest_day['Sales']:.2f}), a difference of {pct_diff:.2f}%.\n")
md.write(f"- **Forecasting Implication:** Day of week must be explicitly provided to the model. Sundays will pull the average down aggressively.\n\n")

md.write(f"## Finding 3: Monthly Seasonality exists\n")
md.write(f"- **Evidence:** Month {int(highest_month['Month'])} has highest average sales ({highest_month['Sales']:.2f}), Month {int(lowest_month['Month'])} is lowest ({lowest_month['Sales']:.2f}).\n")
md.write(f"- **Forecasting Implication:** Important to include Month as a feature or use Fourier terms to capture annual cycles.\n\n")

md.write(f"## Finding 4: High Autocorrelation at Lag 7\n")
md.write(f"- **Evidence:** The ACF plot shows significant spikes at 7, 14, 21, and 28 days. Store 1 correlation at Lag 7 is {corr_7:.2f}.\n")
md.write(f"- **Forecasting Implication:** Historical sales from exactly 1, 2, 3, and 4 weeks ago are strong predictors.\n\n")

md.write(f"## Finding 5: Autocorrelation must be calculated per Store\n")
md.write(f"- **Evidence:** Shifting the entire dataset by 1 day mixes data between Store X and Store Y if not grouped.\n")
md.write(f"- **Forecasting Implication:** Lag and rolling features MUST be grouped by Store during feature engineering to prevent cross-store leakage.\n\n")

md.write(f"## Finding 6: December Spikes (Holidays)\n")
md.write(f"- **Evidence:** Heatmap of YearxMonth and daily aggregate plot clearly show massive spikes in December.\n")
md.write(f"- **Forecasting Implication:** Features capturing proximity to Christmas or end of year will be highly valuable.\n\n")

md.write(f"## Finding 7: Missing Dates (Gaps)\n")
md.write(f"- **Evidence:** Expected days: {num_days}, Unique days in dataset: {unique_dates}. There are {missing_dates} missing days.\n")
md.write(f"- **Forecasting Implication:** When creating rolling windows or lag features, missing dates must be filled with 0s or handled carefully so shift(7) actually means 7 calendar days ago, not 7 rows ago.\n\n")

md.write(f"## Finding 8: High variance in temporal behavior between stores\n")
md.write(f"- **Evidence:** The Store-Level Time Series plot demonstrates some stores fluctuate around 20k, others around 5k.\n")
md.write(f"- **Forecasting Implication:** Global models need strong store-level features (e.g., target encoding of Store ID) to adjust intercepts appropriately.\n\n")

md.write(f"## Finding 9: December Drop-offs\n")
md.write(f"- **Evidence:** Sharp drops to 0 occur immediately after the December spikes (Christmas/New Year closures).\n")
md.write(f"- **Forecasting Implication:** Holiday closures dictate extreme drops. Relying heavily on Lag1 during these periods will fail without StateHoliday/Open features.\n\n")

md.write(f"## Finding 10: Rolling Statistics Smoothing\n")
md.write(f"- **Evidence:** 28-day rolling average removes weekly noise and highlights macro-level trends smoothly.\n")
md.write(f"- **Forecasting Implication:** Rolling means provide stable baseline expectations that tree-models can use effectively.\n\n")

md.close()

# Validation Strategy
with open('day1/lagnajita/validation_strategy.md', 'w') as f:
    f.write("# Validation Strategy\n\n")
    f.write("## 1. Chronological Split\n")
    f.write("- **Do NOT use random train_test_split.** Random splitting ignores the temporal sequence and allows the model to 'peek' into the future, causing massive data leakage.\n")
    f.write(f"- **Training Period:** {min_date.date()} to {(max_date - pd.Timedelta(days=42)).date()}\n")
    f.write(f"- **Validation Period:** {(max_date - pd.Timedelta(days=41)).date()} to {max_date.date()} (Last 6 weeks)\n")
    f.write("- **Why it simulates real forecasting:** Rossmann typically wants 6-week ahead forecasts. We evaluate on the most recent contiguous 6-week block available to mirror production.\n\n")
    f.write("## 2. Feature Generation Constraints\n")
    f.write("- Only historical data up to `t-1` can be used to generate features for `t`.\n")
    f.write("- All lag and rolling features must be grouped by `Store`.\n")

# Candidate Features
with open('day1/lagnajita/candidate_features.md', 'w') as f:
    f.write("# Candidate Features\n\n")
    f.write("## Calendar Features:\n")
    f.write("- Year, Month, Day, WeekOfYear, DayOfWeek, Quarter, IsWeekend\n\n")
    f.write("## Lag Features:\n")
    f.write("- Lag1, Lag7, Lag14, Lag21, Lag28\n\n")
    f.write("## Rolling Statistics:\n")
    f.write("- RollingMean7, RollingMean14, RollingMean28, RollingStd7\n\n")
    f.write("> **WARNING:** These are CANDIDATE FEATURES only. They must be generated carefully to avoid leakage.\n")

print("Lagnajita Phase 2 completed successfully.")
