import nbformat as nbf
import os

nb_ts = nbf.v4.new_notebook()
cells = []

cells.append(nbf.v4.new_markdown_cell("# Time Series Analysis (Lagnajita)\nThis notebook performs time-series analysis, temporal behavior evaluation, and autocorrelation checks."))

cells.append(nbf.v4.new_code_cell("import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\nimport statsmodels.api as sm\n\nsns.set(style='whitegrid')\nplt.rcParams.update({'figure.max_open_warning': 0})"))

cells.append(nbf.v4.new_code_cell("print('Loading data...')\ntrain = pd.read_csv('../../data/train.csv', low_memory=False)"))

cells.append(nbf.v4.new_markdown_cell("## 1 & 2. Date Validation & Time-Series Structure"))
cells.append(nbf.v4.new_code_cell("train['Date'] = pd.to_datetime(train['Date'])\nmin_date = train['Date'].min()\nmax_date = train['Date'].max()\nunique_dates = train['Date'].nunique()\nnum_days = (max_date - min_date).days + 1\nnum_years = num_days / 365.25\n\nprint(f'Min date: {min_date.date()}')\nprint(f'Max date: {max_date.date()}')\nprint(f'Total days expected: {num_days}')\nprint(f'Unique days in dataset: {unique_dates}')\nprint(f'Missing days: {num_days - unique_dates}')\nprint(f'Total years of data: {num_years:.2f}')"))

cells.append(nbf.v4.new_code_cell("# Extract basic temporal features\ntrain['Year'] = train['Date'].dt.year\ntrain['Month'] = train['Date'].dt.month\ntrain['DayOfWeek'] = train['Date'].dt.dayofweek + 1\ntrain['YearMonth'] = train['Date'].dt.to_period('M')"))

cells.append(nbf.v4.new_markdown_cell("## 3 & 4. Aggregate Daily Sales & Daily Trend with Rolling Averages"))
cells.append(nbf.v4.new_code_cell("daily_sales = train.groupby('Date')['Sales'].sum().reset_index()\ndaily_sales = daily_sales.sort_values('Date').set_index('Date')\n\n# Rolling averages\ndaily_sales['Rolling_7'] = daily_sales['Sales'].rolling(window=7, min_periods=1).mean()\ndaily_sales['Rolling_28'] = daily_sales['Sales'].rolling(window=28, min_periods=1).mean()\n\nplt.figure(figsize=(15, 6))\nplt.plot(daily_sales.index, daily_sales['Sales'], label='Daily Sales', alpha=0.5)\nplt.plot(daily_sales.index, daily_sales['Rolling_7'], label='7-Day Rolling', color='red')\nplt.plot(daily_sales.index, daily_sales['Rolling_28'], label='28-Day Rolling', color='black')\nplt.title('Total Daily Sales Across Stores')\nplt.legend()\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 5. Weekly Seasonality"))
cells.append(nbf.v4.new_code_cell("weekly_sales = train.groupby('DayOfWeek')['Sales'].mean().reset_index()\nsns.barplot(data=weekly_sales, x='DayOfWeek', y='Sales')\nplt.title('Average Sales by Day of Week')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 6. Monthly Seasonality"))
cells.append(nbf.v4.new_code_cell("monthly_sales = train.groupby('Month')['Sales'].mean().reset_index()\nsns.barplot(data=monthly_sales, x='Month', y='Sales')\nplt.title('Average Sales by Month')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 7. Yearly Trend"))
cells.append(nbf.v4.new_code_cell("yearly_sales = train.groupby('Year')['Sales'].agg(['mean', 'sum']).reset_index()\nsns.barplot(data=yearly_sales, x='Year', y='mean')\nplt.title('Average Sales by Year')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 8. Year-Month Heatmap Analysis"))
cells.append(nbf.v4.new_code_cell("ym_sales = train.groupby(['Year', 'Month'])['Sales'].mean().unstack()\nplt.figure(figsize=(10, 6))\nsns.heatmap(ym_sales, cmap='YlGnBu', annot=False)\nplt.title('Average Sales Heatmap (Year x Month)')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 9, 10, & 11. Lag Features and Autocorrelation (ACF)"))
cells.append(nbf.v4.new_code_cell("# We evaluate this on a single store (Store 1) to examine autocorrelation properly without blending series.\nstore_sample = train[train['Store'] == 1].sort_values('Date').copy()\n\nplt.figure(figsize=(12, 6))\nsm.graphics.tsa.plot_acf(store_sample['Sales'], lags=40, zero=False)\nplt.title('Autocorrelation Function (ACF) - Store 1')\nplt.show()\n\ncorr_7 = store_sample['Sales'].corr(store_sample['Sales'].shift(7))\nprint(f'Lag 7 Correlation for Store 1: {corr_7:.4f}')"))

cells.append(nbf.v4.new_markdown_cell("## 12. Store-Level Time Series Comparison\nComparing a high, median, and low performing store."))
cells.append(nbf.v4.new_code_cell("store_perf = train.groupby('Store')['Sales'].mean()\nhigh_store = store_perf.idxmax()\nlow_store = store_perf.idxmin()\nmedian_store = store_perf.argsort().iloc[len(store_perf)//2]\n\nhigh_df = train[train['Store'] == high_store].sort_values('Date')\nlow_df = train[train['Store'] == low_store].sort_values('Date')\nmed_df = train[train['Store'] == median_store].sort_values('Date')\n\nplt.figure(figsize=(15, 6))\nplt.plot(high_df['Date'], high_df['Sales'], label=f'High (Store {high_store})', alpha=0.7)\nplt.plot(med_df['Date'], med_df['Sales'], label=f'Median (Store {median_store})', alpha=0.7)\nplt.plot(low_df['Date'], low_df['Sales'], label=f'Low (Store {low_store})', alpha=0.7)\nplt.title('Store-Level Sales Over Time')\nplt.legend()\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 13. Store x Weekday Temporal Behavior"))
cells.append(nbf.v4.new_code_cell("st_wd_sales = train.groupby(['DayOfWeek', 'Store'])['Sales'].mean().unstack()\nplt.figure(figsize=(12, 6))\nsns.heatmap(st_wd_sales.iloc[:, :50], cmap='YlGnBu', cbar=True)\nplt.title('Store x Weekday Sales Heatmap (Sample of 50 stores)')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 17. Validation Strategy Planning"))
cells.append(nbf.v4.new_code_cell("print('Based on the data sequence, the chronlogical validation strategy should be:')\nprint(f'Train Period: {min_date.date()} to {(max_date - pd.Timedelta(days=42)).date()}')\nprint(f'Validation Period: {(max_date - pd.Timedelta(days=41)).date()} to {max_date.date()} (Last 6 weeks)')"))

nb_ts.cells = cells

with open('e:/Rossmann-Sales-Forecasting/day1/lagnajita/01_time_series_analysis.ipynb', 'w') as f:
    nbf.write(nb_ts, f)

print("Lagnajita notebook created.")
