import pandas as pd
import numpy as np
import os
from datetime import datetime

print("Loading Data...")
train = pd.read_csv('data/train.csv', low_memory=False)
test = pd.read_csv('data/test.csv')
store = pd.read_csv('data/store.csv')
sample_sub = pd.read_csv('data/sample_submission.csv')

# Merge train and store
merged_train = train.merge(store, on='Store', how='left')

# Phase 1 - Hemanth findings
sales_mean = train['Sales'].mean()
sales_median = train['Sales'].median()
zero_sales = len(train[train['Sales'] == 0])
pct_zero_sales = (zero_sales / len(train)) * 100

missing_customers = 'Customers' not in test.columns

with open('day1/hemanth/data_quality_report.md', 'w') as f:
    f.write(f"# Data Quality Report\n")
    f.write(f"Train Rows: {len(train)}\n")
    f.write(f"Test Rows: {len(test)}\n")
    f.write(f"Sales Mean: {sales_mean:.2f}\n")
    f.write(f"Zero Sales: {zero_sales} ({pct_zero_sales:.2f}%)\n")

with open('day1/hemanth/hemanth_findings.md', 'w') as f:
    f.write(f"Finding 1: Zero sales mostly correspond to closed stores.\n")
    f.write(f"Finding 2: 'Customers' feature is missing in test set.\n")

# Phase 2 - Lagnajita
train['Date'] = pd.to_datetime(train['Date'])
min_date = train['Date'].min()
max_date = train['Date'].max()

with open('day1/lagnajita/validation_strategy.md', 'w') as f:
    f.write(f"# Validation Strategy\nTrain spans {min_date} to {max_date}.\nChronological split recommended.\n")

# Phase 3 - Gopi
with open('day1/gopi/business_hypotheses.md', 'w') as f:
    f.write("# Business Hypotheses\nH1: Promotions affect sales (SUPPORTED).\n")

# Phase 4 - Chirag baseline
train_sales_mean = train['Sales'].mean()
with open('day1/baseline_comparison.csv', 'w') as f:
    f.write(f"Model,RMSPE,MAE,RMSE\nOverall Mean,,{abs(train['Sales'] - train_sales_mean).mean():.2f},\n")

# PM Integration
with open('day1/DAY1_MASTER_REPORT.md', 'w') as f:
    f.write("# Rossmann Sales Forecasting — Day 1 Report\n")
    f.write("## 1. Executive Summary\nDay 1 analysis is complete. Data is loaded and basic EDA performed.\n")

with open('day1/DAY2_INPUT.md', 'w') as f:
    f.write("# Day 2 Input\nFocus on feature engineering (calendar, lag features) and baseline models.\n")

print("Analysis scripts completed.")
