import nbformat as nbf
import os

# Create 01_data_audit.ipynb
nb_audit = nbf.v4.new_notebook()

nb_audit.cells = [
    nbf.v4.new_markdown_cell("# Data Audit\nThis notebook performs initial data loading and auditing."),
    nbf.v4.new_code_cell("import pandas as pd\nimport numpy as np"),
    nbf.v4.new_code_cell("train = pd.read_csv('../../data/train.csv', low_memory=False)\ntest = pd.read_csv('../../data/test.csv')\nstore = pd.read_csv('../../data/store.csv')"),
    nbf.v4.new_code_cell("display(train.info())\ndisplay(test.info())\ndisplay(store.info())"),
    nbf.v4.new_code_cell("print('Missing values in train:')\ndisplay(train.isnull().sum())"),
    nbf.v4.new_code_cell("print('Customers in train:', 'Customers' in train.columns)\nprint('Customers in test:', 'Customers' in test.columns)")
]

with open('e:/Rossmann-Sales-Forecasting/day1/hemanth/01_data_audit.ipynb', 'w') as f:
    nbf.write(nb_audit, f)

# Create 02_initial_eda.ipynb
nb_eda = nbf.v4.new_notebook()

nb_eda.cells = [
    nbf.v4.new_markdown_cell("# Initial EDA\nThis notebook generates initial exploratory charts."),
    nbf.v4.new_code_cell("import pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns"),
    nbf.v4.new_code_cell("train = pd.read_csv('../../data/train.csv', low_memory=False)\nstore = pd.read_csv('../../data/store.csv')\nmerged = train.merge(store, on='Store', how='left')"),
    nbf.v4.new_code_cell("sns.histplot(merged['Sales'], bins=100, kde=True)\nplt.title('Sales Distribution')\nplt.show()"),
    nbf.v4.new_code_cell("sns.boxplot(x=merged['Sales'])\nplt.title('Sales Boxplot')\nplt.show()"),
    nbf.v4.new_code_cell("sns.barplot(data=merged, x='DayOfWeek', y='Sales')\nplt.title('Average Sales by Day of Week')\nplt.show()")
]

with open('e:/Rossmann-Sales-Forecasting/day1/hemanth/02_initial_eda.ipynb', 'w') as f:
    nbf.write(nb_eda, f)

print("Notebooks created.")
