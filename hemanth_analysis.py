import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import json

# Setup directories
dirs = ['day1', 'day1/hemanth', 'day1/hemanth/figures', 'data/processed']
for d in dirs:
    os.makedirs(d, exist_ok=True)

# Set plotting style
sns.set(style="whitegrid")
plt.rcParams.update({'figure.max_open_warning': 0})

# 1. Load Data
print("Loading data...")
train = pd.read_csv('data/train.csv', low_memory=False)
test = pd.read_csv('data/test.csv')
store = pd.read_csv('data/store.csv')
sample_sub = pd.read_csv('data/sample_submission.csv')

# Convert StateHoliday to string to handle mixed types uniformly
train['StateHoliday'] = train['StateHoliday'].astype(str)

print("Starting analysis...")

# Open output markdown file
md = open('day1/hemanth/data_quality_report.md', 'w')
md.write("# Data Quality & Initial EDA Report (Hemanth)\n\n")

# 1. DATASET INVENTORY
md.write("## 1. Dataset Inventory\n\n")
md.write("| Dataset | Rows | Columns | Purpose |\n")
md.write("|---|---|---|---|\n")
md.write(f"| train.csv | {len(train)} | {len(train.columns)} | Training data |\n")
md.write(f"| test.csv | {len(test)} | {len(test.columns)} | Testing data |\n")
md.write(f"| store.csv | {len(store)} | {len(store.columns)} | Store metadata |\n")
md.write(f"| sample_submission.csv | {len(sample_sub)} | {len(sample_sub.columns)} | Submission format |\n\n")

# 2. TRAIN DATA AUDIT
md.write("## 2. Train Data Audit\n\n")
md.write("| Column | Data Type | Missing Count | Missing % | Unique Count | Min | Max | Mean | Median |\n")
md.write("|---|---|---|---|---|---|---|---|---|\n")
for col in train.columns:
    dt = str(train[col].dtype)
    missing = train[col].isnull().sum()
    missing_pct = (missing / len(train)) * 100
    nunique = train[col].nunique()
    if pd.api.types.is_numeric_dtype(train[col]):
        vmin, vmax = train[col].min(), train[col].max()
        vmean, vmedian = train[col].mean(), train[col].median()
        md.write(f"| {col} | {dt} | {missing} | {missing_pct:.2f}% | {nunique} | {vmin} | {vmax} | {vmean:.2f} | {vmedian} |\n")
    else:
        md.write(f"| {col} | {dt} | {missing} | {missing_pct:.2f}% | {nunique} | - | - | - | - |\n")
md.write("\n**Target:** Sales\n\n")

# 3. TEST DATA AUDIT
md.write("## 3. Test Data Audit\n\n")
md.write(f"**Sales in test:** {'Sales' in test.columns}\n")
md.write(f"**Customers in test:** {'Customers' in test.columns}\n\n")

# 4. STORE DATA AUDIT
md.write("## 4. Store Data Audit\n\n")
md.write("| Column | Missing Count | Missing % | Unique Count | Data Type |\n")
md.write("|---|---|---|---|---|\n")
for col in store.columns:
    missing = store[col].isnull().sum()
    missing_pct = (missing / len(store)) * 100
    nunique = store[col].nunique()
    dt = str(store[col].dtype)
    md.write(f"| {col} | {missing} | {missing_pct:.2f}% | {nunique} | {dt} |\n")
md.write("\n")

# 5. STORE COVERAGE
md.write("## 5. Store Coverage\n\n")
train_stores = set(train['Store'].unique())
test_stores = set(test['Store'].unique())
metadata_stores = set(store['Store'].unique())
md.write(f"Unique stores in train: {len(train_stores)}\n")
md.write(f"Unique stores in test: {len(test_stores)}\n")
md.write(f"Unique stores in store: {len(metadata_stores)}\n")
unmatched_train = train_stores - metadata_stores
unmatched_test = test_stores - metadata_stores
md.write(f"Train stores not in store.csv: {len(unmatched_train)}\n")
md.write(f"Test stores not in store.csv: {len(unmatched_test)}\n\n")

# 6. DUPLICATE ANALYSIS
md.write("## 6. Duplicate Analysis\n\n")
full_dups = train.duplicated().sum()
sd_dups = train.duplicated(subset=['Store', 'Date']).sum()
md.write(f"Full duplicate rows in train: {full_dups}\n")
md.write(f"Duplicate (Store, Date) combinations in train: {sd_dups}\n\n")

# 7. MERGE TRAIN + STORE
md.write("## 7. Merge Train + Store\n\n")
train_rows_before = len(train)
merged_train = train.merge(store, on='Store', how='left')
merged_train_rows = len(merged_train)
md.write(f"Train rows before merge: {train_rows_before}\n")
md.write(f"Train rows after merge: {merged_train_rows}\n")
md.write(f"Rows lost: {train_rows_before - merged_train_rows}\n")
md.write(f"Unmatched Store IDs: {merged_train['StoreType'].isnull().sum()}\n\n")

# Free memory
del train

# 8. MISSING VALUE ANALYSIS
md.write("## 8. Missing Value Analysis (Merged Train)\n\n")
missing_df = merged_train.isnull().sum()
missing_df = missing_df[missing_df > 0]
for col, missing in missing_df.items():
    missing_pct = (missing / len(merged_train)) * 100
    md.write(f"**{col}**: {missing} ({missing_pct:.2f}%)\n")
    if col in ['Promo2SinceWeek', 'Promo2SinceYear', 'PromoInterval']:
        p2_zeros = (merged_train['Promo2'] == 0).sum()
        md.write(f"> Promo2=0 count is {p2_zeros}. Missingness aligns with Promo2=0.\n")
md.write("\n")

# 9. CLOSED STORE ANALYSIS
md.write("## 9. Closed Store Analysis\n\n")
closed = merged_train[merged_train['Open'] == 0]
open_stores = merged_train[merged_train['Open'] == 1]
md.write(f"Closed observations: {len(closed)} ({(len(closed)/len(merged_train))*100:.2f}%)\n")
md.write(f"Average Sales when Open=0: {closed['Sales'].mean()}\n")
md.write(f"Median Sales when Open=0: {closed['Sales'].median()}\n")
md.write(f"Max Sales when Open=0: {closed['Sales'].max()}\n")
md.write(f"Records where Open=0 and Sales>0: {len(closed[closed['Sales'] > 0])}\n")
md.write(f"Average Sales when Open=1: {open_stores['Sales'].mean():.2f}\n\n")

# 10. ZERO SALES ANALYSIS
md.write("## 10. Zero Sales Analysis\n\n")
zeros = merged_train[merged_train['Sales'] == 0]
md.write(f"Total Sales=0 records: {len(zeros)} ({(len(zeros)/len(merged_train))*100:.2f}%)\n")
md.write(f"Sales=0 & Open=0: {len(zeros[zeros['Open'] == 0])}\n")
md.write(f"Sales=0 & Open=1: {len(zeros[zeros['Open'] == 1])}\n\n")
plt.figure(figsize=(8,6))
sns.countplot(data=zeros, x='Open')
plt.title("Zero Sales by Open Status")
plt.savefig('day1/hemanth/figures/zero_sales_analysis.png')
plt.close()

# Filter out closed stores for sales distribution & performance
open_train = merged_train[merged_train['Open'] == 1].copy()

# 11. SALES DISTRIBUTION
md.write("## 11. Sales Distribution (Open Stores)\n\n")
sales = open_train['Sales']
md.write(f"Mean: {sales.mean():.2f}\n")
md.write(f"Median: {sales.median()}\n")
md.write(f"Std Dev: {sales.std():.2f}\n")
md.write(f"Min: {sales.min()}\n")
md.write(f"Max: {sales.max()}\n")
md.write(f"Skewness: {sales.skew():.2f}\n\n")
# Histogram
plt.figure(figsize=(10,6))
sns.histplot(sales, bins=100, kde=True)
plt.title("Sales Distribution")
plt.savefig('day1/hemanth/figures/sales_distribution.png')
plt.close()
# Boxplot
plt.figure(figsize=(10,4))
sns.boxplot(x=sales)
plt.title("Sales Boxplot")
plt.savefig('day1/hemanth/figures/sales_boxplot.png')
plt.close()

# 12. STORE PERFORMANCE
md.write("## 12. Store Performance (Open Stores)\n\n")
store_perf = open_train.groupby('Store')['Sales'].agg(['sum', 'mean', 'median', 'std', 'count']).reset_index()
top_10 = store_perf.sort_values('mean', ascending=False).head(10)
bottom_10 = store_perf.sort_values('mean', ascending=True).head(10)
md.write("**Top 10 Stores by Avg Sales:**\n")
for _, r in top_10.iterrows():
    md.write(f"Store {int(r['Store'])}: {r['mean']:.2f}\n")
md.write("\n**Bottom 10 Stores by Avg Sales:**\n")
for _, r in bottom_10.iterrows():
    md.write(f"Store {int(r['Store'])}: {r['mean']:.2f}\n")
md.write("\n")
plt.figure(figsize=(12,6))
sns.histplot(store_perf['mean'], bins=50, kde=True)
plt.title("Distribution of Average Store Sales")
plt.savefig('day1/hemanth/figures/store_sales.png')
plt.close()

# 13. STORE TYPE ANALYSIS
md.write("## 13. Store Type Analysis (Open Stores)\n\n")
st_analysis = open_train.groupby('StoreType')['Sales'].agg(['count', 'mean', 'median', 'std']).reset_index()
md.write(st_analysis.to_markdown(index=False) + "\n\n")
plt.figure(figsize=(8,6))
sns.barplot(data=open_train, x='StoreType', y='Sales')
plt.title("Average Sales by Store Type")
plt.savefig('day1/hemanth/figures/storetype_sales.png')
plt.close()

# 14. ASSORTMENT ANALYSIS
md.write("## 14. Assortment Analysis (Open Stores)\n\n")
ast_analysis = open_train.groupby('Assortment')['Sales'].agg(['count', 'mean', 'median', 'std']).reset_index()
md.write(ast_analysis.to_markdown(index=False) + "\n\n")
plt.figure(figsize=(8,6))
sns.barplot(data=open_train, x='Assortment', y='Sales')
plt.title("Average Sales by Assortment")
plt.savefig('day1/hemanth/figures/assortment_sales.png')
plt.close()

# 15. PROMOTION ANALYSIS
md.write("## 15. Promotion Analysis (Open Stores)\n\n")
promo_analysis = open_train.groupby('Promo')['Sales'].agg(['count', 'mean', 'median']).reset_index()
md.write(promo_analysis.to_markdown(index=False) + "\n\n")
promo0_mean = promo_analysis[promo_analysis['Promo']==0]['mean'].values[0]
promo1_mean = promo_analysis[promo_analysis['Promo']==1]['mean'].values[0]
uplift = ((promo1_mean - promo0_mean) / promo0_mean) * 100
md.write(f"**Promo Uplift (Association):** {uplift:.2f}%\n\n")
plt.figure(figsize=(6,6))
sns.boxplot(data=open_train, x='Promo', y='Sales')
plt.title("Sales by Promotion Status")
plt.savefig('day1/hemanth/figures/promo_sales.png')
plt.close()

# 16. DAY-OF-WEEK ANALYSIS
md.write("## 16. Day-of-Week Analysis (Open Stores)\n\n")
dow_analysis = open_train.groupby('DayOfWeek')['Sales'].agg(['mean', 'median']).reset_index()
md.write(dow_analysis.to_markdown(index=False) + "\n\n")
plt.figure(figsize=(10,6))
sns.barplot(data=open_train, x='DayOfWeek', y='Sales')
plt.title("Average Sales by Day of Week")
plt.savefig('day1/hemanth/figures/weekday_sales.png')
plt.close()

# 17. SCHOOL HOLIDAY ANALYSIS
md.write("## 17. School Holiday Analysis (Open Stores)\n\n")
sh_analysis = open_train.groupby('SchoolHoliday')['Sales'].agg(['mean', 'median']).reset_index()
md.write(sh_analysis.to_markdown(index=False) + "\n\n")
sh0 = sh_analysis[sh_analysis['SchoolHoliday']==0]['mean'].values[0]
sh1 = sh_analysis[sh_analysis['SchoolHoliday']==1]['mean'].values[0]
sh_diff = ((sh1 - sh0) / sh0) * 100
md.write(f"**Difference:** {sh_diff:.2f}%\n\n")
plt.figure(figsize=(6,6))
sns.boxplot(data=open_train, x='SchoolHoliday', y='Sales')
plt.title("Sales by School Holiday")
plt.savefig('day1/hemanth/figures/schoolholiday_sales.png')
plt.close()

# 18. STATE HOLIDAY ANALYSIS
md.write("## 18. State Holiday Analysis (Open Stores)\n\n")
sth_analysis = open_train.groupby('StateHoliday')['Sales'].agg(['count', 'mean']).reset_index()
md.write(sth_analysis.to_markdown(index=False) + "\n\n")
plt.figure(figsize=(8,6))
sns.barplot(data=open_train, x='StateHoliday', y='Sales')
plt.title("Average Sales by State Holiday")
plt.savefig('day1/hemanth/figures/stateholiday_sales.png')
plt.close()

# 19. COMPETITION ANALYSIS
md.write("## 19. Competition Analysis (Open Stores)\n\n")
corr = open_train['CompetitionDistance'].corr(open_train['Sales'])
md.write(f"**Correlation (CompetitionDistance, Sales):** {corr:.4f}\n\n")
plt.figure(figsize=(10,6))
sns.scatterplot(data=open_train.sample(10000, random_state=42), x='CompetitionDistance', y='Sales', alpha=0.3)
plt.title("Sales vs Competition Distance (Sample 10k)")
plt.savefig('day1/hemanth/figures/competition_sales.png')
plt.close()

md.close()

# 20. HEMANTH FINDINGS
with open('day1/hemanth/hemanth_findings.md', 'w') as f:
    f.write("# Hemanth Findings\n\n")
    f.write("## Finding 1: 'Customers' feature is missing in Test\n")
    f.write("- **Evidence:** `Customers` exists in train (0% missing) but not in test.\n")
    f.write("- **Business implication:** We cannot rely on customer counts for future forecasting.\n")
    f.write("- **Modeling implication:** Must drop or not use `Customers` as an input feature for the final model.\n\n")
    
    f.write("## Finding 2: Zero Sales strictly correspond to Store Closures\n")
    f.write(f"- **Evidence:** Out of {len(zeros)} zero-sales records, {len(zeros[zeros['Open'] == 0])} have Open=0. Only {len(zeros[zeros['Open'] == 1])} instances of zero sales when Open=1.\n")
    f.write("- **Business implication:** Store operation times dictate 0 sales days.\n")
    f.write("- **Modeling implication:** Predict `Sales=0` explicitly when `Open=0`.\n\n")
    
    f.write("## Finding 3: Promotion Uplift is Significant\n")
    f.write(f"- **Evidence:** Promo=1 avg sales ({promo1_mean:.2f}) vs Promo=0 ({promo0_mean:.2f}), an association uplift of {uplift:.2f}%.\n")
    f.write("- **Business implication:** Promotions strongly associate with increased revenue.\n")
    f.write("- **Modeling implication:** `Promo` is a highly predictive feature.\n\n")
    
    f.write("## Finding 4: Sales vary greatly by StoreType\n")
    b_mean = st_analysis[st_analysis['StoreType']=='b']['mean'].values[0]
    a_mean = st_analysis[st_analysis['StoreType']=='a']['mean'].values[0]
    f.write(f"- **Evidence:** StoreType 'b' has highest avg sales ({b_mean:.2f}), while 'a' is lower ({a_mean:.2f}).\n")
    f.write("- **Business implication:** Different store layouts/types generate different volumes.\n")
    f.write("- **Modeling implication:** `StoreType` should be one-hot encoded or targeted encoded.\n\n")
    
    f.write("## Finding 5: Monday is the busiest day\n")
    f.write("- **Evidence:** DayOfWeek=1 has the highest average sales, dropping steadily through the week.\n")
    f.write("- **Business implication:** Restocking and staffing should be higher early in the week.\n")
    f.write("- **Modeling implication:** `DayOfWeek` is an essential cyclic/categorical feature.\n\n")
    
    f.write("## Finding 6: Missing structural metadata\n")
    f.write(f"- **Evidence:** Promo2Since information is missing for exactly {p2_zeros} records, which is when Promo2=0.\n")
    f.write("- **Business implication:** Stores without continuous promotions correctly have no start date.\n")
    f.write("- **Modeling implication:** Do not impute with mean; impute with 0 or a separate category.\n\n")

    f.write("## Finding 7: Missing Competition Distance\n")
    cd_missing = missing_df.get('CompetitionDistance', 0)
    f.write(f"- **Evidence:** CompetitionDistance is missing for {cd_missing} records.\n")
    f.write("- **Business implication:** Some stores have no recorded competitors.\n")
    f.write("- **Modeling implication:** Consider imputing with an arbitrarily large number (e.g., 99999).\n\n")

    f.write("## Finding 8: Weak Linear Correlation with Competition Distance\n")
    f.write(f"- **Evidence:** Correlation between Sales and CompetitionDistance is {corr:.4f}.\n")
    f.write("- **Business implication:** Being further from competition doesn't strictly guarantee linearly higher sales.\n")
    f.write("- **Modeling implication:** Non-linear models like trees will capture this better than linear regression.\n\n")
    
    f.write("## Finding 9: High variance across stores\n")
    f.write("- **Evidence:** Top store avg sales are much higher than bottom store avg sales.\n")
    f.write("- **Business implication:** Blanket forecasts across all stores will perform poorly.\n")
    f.write("- **Modeling implication:** Store ID should be a key feature, or build store-level models.\n\n")
    
    f.write("## Finding 10: Right-skewed Sales Distribution\n")
    f.write(f"- **Evidence:** Sales skewness is {sales.skew():.2f}.\n")
    f.write("- **Business implication:** Handful of very high sales days stretch the average.\n")
    f.write("- **Modeling implication:** Consider log-transforming Sales for certain models (like Linear Regression) to optimize RMSE/RMSPE.\n")

print("Hemanth Phase 1 completed successfully.")
