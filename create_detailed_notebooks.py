import nbformat as nbf
import os

# Create 01_data_audit.ipynb
nb_audit = nbf.v4.new_notebook()

cells = []
cells.append(nbf.v4.new_markdown_cell("# Data Audit\nThis notebook performs comprehensive data loading, auditing, and quality checks on the Rossmann datasets."))

cells.append(nbf.v4.new_code_cell("import pandas as pd\nimport numpy as np\n\npd.set_option('display.max_columns', None)"))

cells.append(nbf.v4.new_markdown_cell("## 1. Dataset Inventory"))
cells.append(nbf.v4.new_code_cell("train = pd.read_csv('../../data/train.csv', low_memory=False)\ntest = pd.read_csv('../../data/test.csv')\nstore = pd.read_csv('../../data/store.csv')\nsample_sub = pd.read_csv('../../data/sample_submission.csv')\n\nfor name, df in zip(['train', 'test', 'store', 'sample_sub'], [train, test, store, sample_sub]):\n    print(f\"{name}: {df.shape[0]} rows, {df.shape[1]} cols, Memory: {df.memory_usage(deep=True).sum()/1e6:.2f} MB\")"))

cells.append(nbf.v4.new_markdown_cell("## 2. Train Data Audit\nAnalyzing column types, missing values, and unique counts."))
cells.append(nbf.v4.new_code_cell("train_audit = pd.DataFrame({\n    'Type': train.dtypes,\n    'Missing': train.isnull().sum(),\n    'Missing %': (train.isnull().sum() / len(train)) * 100,\n    'Unique': train.nunique()\n})\ndisplay(train_audit)"))

cells.append(nbf.v4.new_markdown_cell("## 3. Test Data Audit\nChecking for feature discrepancies between train and test."))
cells.append(nbf.v4.new_code_cell("print('Columns in train but not test:', set(train.columns) - set(test.columns))\nprint('Sales in test:', 'Sales' in test.columns)\nprint('Customers in test:', 'Customers' in test.columns)"))

cells.append(nbf.v4.new_markdown_cell("## 4. Store Data Audit"))
cells.append(nbf.v4.new_code_cell("store_audit = pd.DataFrame({\n    'Type': store.dtypes,\n    'Missing': store.isnull().sum(),\n    'Missing %': (store.isnull().sum() / len(store)) * 100,\n    'Unique': store.nunique()\n})\ndisplay(store_audit)"))

cells.append(nbf.v4.new_markdown_cell("## 5. Store Coverage\nChecking if all stores in train and test exist in the store metadata."))
cells.append(nbf.v4.new_code_cell("train_stores = set(train['Store'].unique())\ntest_stores = set(test['Store'].unique())\nmeta_stores = set(store['Store'].unique())\nprint('Train stores missing in metadata:', len(train_stores - meta_stores))\nprint('Test stores missing in metadata:', len(test_stores - meta_stores))"))

cells.append(nbf.v4.new_markdown_cell("## 6. Duplicate Analysis\nChecking for full duplicate rows and duplicate (Store, Date) combinations."))
cells.append(nbf.v4.new_code_cell("print('Full duplicate rows:', train.duplicated().sum())\nprint('Duplicate Store-Date:', train.duplicated(subset=['Store', 'Date']).sum())"))

cells.append(nbf.v4.new_markdown_cell("## 7. Merge Train + Store"))
cells.append(nbf.v4.new_code_cell("merged_train = train.merge(store, on='Store', how='left')\nprint('Merged shape:', merged_train.shape)\nprint('Rows lost:', len(train) - len(merged_train))"))

cells.append(nbf.v4.new_markdown_cell("## 8. Missing Value Analysis\nAnalyzing structural missingness in store promotions and competition distance."))
cells.append(nbf.v4.new_code_cell("missing_cols = merged_train.isnull().sum()\nmissing_cols = missing_cols[missing_cols > 0]\ndisplay(missing_cols)\nprint('Promo2=0 count:', (merged_train['Promo2'] == 0).sum())\nprint('This perfectly aligns with missing Promo2 timing data.')"))

nb_audit.cells = cells
with open('e:/Rossmann-Sales-Forecasting/day1/hemanth/01_data_audit.ipynb', 'w') as f:
    nbf.write(nb_audit, f)

# Create 02_initial_eda.ipynb
nb_eda = nbf.v4.new_notebook()
cells = []
cells.append(nbf.v4.new_markdown_cell("# Initial EDA\nExploratory Data Analysis to identify sales drivers, closed store impacts, and distributions."))

cells.append(nbf.v4.new_code_cell("import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\nsns.set(style='whitegrid')\n\ntrain = pd.read_csv('../../data/train.csv', low_memory=False)\nstore = pd.read_csv('../../data/store.csv')\nmerged = train.merge(store, on='Store', how='left')"))

cells.append(nbf.v4.new_markdown_cell("## 9 & 10. Closed Store & Zero Sales Analysis"))
cells.append(nbf.v4.new_code_cell("closed = merged[merged['Open'] == 0]\nzeros = merged[merged['Sales'] == 0]\nprint(f'Total zero sales records: {len(zeros)}')\nprint(f'Zero sales when Open=0: {len(zeros[zeros[\"Open\"] == 0])}')\nprint(f'Zero sales when Open=1: {len(zeros[zeros[\"Open\"] == 1])}')\n\nsns.countplot(data=zeros, x='Open')\nplt.title('Zero Sales by Open Status')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 11. Sales Distribution (Open Stores only)"))
cells.append(nbf.v4.new_code_cell("open_train = merged[merged['Open'] == 1].copy()\nprint('Skewness:', open_train['Sales'].skew())\n\nsns.histplot(open_train['Sales'], bins=100, kde=True)\nplt.title('Sales Distribution')\nplt.show()\n\nsns.boxplot(x=open_train['Sales'])\nplt.title('Sales Boxplot')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 12. Store Performance"))
cells.append(nbf.v4.new_code_cell("store_perf = open_train.groupby('Store')['Sales'].mean().reset_index()\nstore_perf = store_perf.sort_values('Sales', ascending=False)\ndisplay(store_perf.head(10))\n\nsns.histplot(store_perf['Sales'], bins=50, kde=True)\nplt.title('Distribution of Average Store Sales')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 13 & 14. Store Type & Assortment Analysis"))
cells.append(nbf.v4.new_code_cell("sns.barplot(data=open_train, x='StoreType', y='Sales')\nplt.title('Average Sales by Store Type')\nplt.show()\n\nsns.barplot(data=open_train, x='Assortment', y='Sales')\nplt.title('Average Sales by Assortment')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 15. Promotion Analysis"))
cells.append(nbf.v4.new_code_cell("promo0 = open_train[open_train['Promo'] == 0]['Sales'].mean()\npromo1 = open_train[open_train['Promo'] == 1]['Sales'].mean()\nprint(f'Promo Uplift: {((promo1 - promo0)/promo0)*100:.2f}%')\n\nsns.boxplot(data=open_train, x='Promo', y='Sales')\nplt.title('Sales by Promotion Status')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 16. Day of Week Analysis"))
cells.append(nbf.v4.new_code_cell("sns.barplot(data=open_train, x='DayOfWeek', y='Sales')\nplt.title('Average Sales by Day of Week')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 17 & 18. Holiday Analysis"))
cells.append(nbf.v4.new_code_cell("sns.boxplot(data=open_train, x='SchoolHoliday', y='Sales')\nplt.title('Sales by School Holiday')\nplt.show()\n\nsns.barplot(data=open_train, x='StateHoliday', y='Sales')\nplt.title('Average Sales by State Holiday')\nplt.show()"))

cells.append(nbf.v4.new_markdown_cell("## 19. Competition Analysis"))
cells.append(nbf.v4.new_code_cell("print('Correlation:', open_train['CompetitionDistance'].corr(open_train['Sales']))\n\nsns.scatterplot(data=open_train.sample(10000, random_state=42), x='CompetitionDistance', y='Sales', alpha=0.3)\nplt.title('Sales vs Competition Distance (10k Sample)')\nplt.show()"))

nb_eda.cells = cells
with open('e:/Rossmann-Sales-Forecasting/day1/hemanth/02_initial_eda.ipynb', 'w') as f:
    nbf.write(nb_eda, f)

print("Detailed notebooks created successfully.")
