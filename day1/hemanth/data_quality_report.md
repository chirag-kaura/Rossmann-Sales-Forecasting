# Data Quality & Initial EDA Report (Hemanth)

## 1. Dataset Inventory

| Dataset | Rows | Columns | Purpose |
|---|---|---|---|
| train.csv | 1017209 | 9 | Training data |
| test.csv | 41088 | 8 | Testing data |
| store.csv | 1115 | 10 | Store metadata |
| sample_submission.csv | 41088 | 2 | Submission format |

## 2. Train Data Audit

| Column | Data Type | Missing Count | Missing % | Unique Count | Min | Max | Mean | Median |
|---|---|---|---|---|---|---|---|---|
| Store | int64 | 0 | 0.00% | 1115 | 1 | 1115 | 558.43 | 558.0 |
| DayOfWeek | int64 | 0 | 0.00% | 7 | 1 | 7 | 4.00 | 4.0 |
| Date | object | 0 | 0.00% | 942 | - | - | - | - |
| Sales | int64 | 0 | 0.00% | 21734 | 0 | 41551 | 5773.82 | 5744.0 |
| Customers | int64 | 0 | 0.00% | 4086 | 0 | 7388 | 633.15 | 609.0 |
| Open | int64 | 0 | 0.00% | 2 | 0 | 1 | 0.83 | 1.0 |
| Promo | int64 | 0 | 0.00% | 2 | 0 | 1 | 0.38 | 0.0 |
| StateHoliday | object | 0 | 0.00% | 4 | - | - | - | - |
| SchoolHoliday | int64 | 0 | 0.00% | 2 | 0 | 1 | 0.18 | 0.0 |

**Target:** Sales

## 3. Test Data Audit

**Sales in test:** False
**Customers in test:** False

## 4. Store Data Audit

| Column | Missing Count | Missing % | Unique Count | Data Type |
|---|---|---|---|---|
| Store | 0 | 0.00% | 1115 | int64 |
| StoreType | 0 | 0.00% | 4 | object |
| Assortment | 0 | 0.00% | 3 | object |
| CompetitionDistance | 3 | 0.27% | 654 | float64 |
| CompetitionOpenSinceMonth | 354 | 31.75% | 12 | float64 |
| CompetitionOpenSinceYear | 354 | 31.75% | 23 | float64 |
| Promo2 | 0 | 0.00% | 2 | int64 |
| Promo2SinceWeek | 544 | 48.79% | 24 | float64 |
| Promo2SinceYear | 544 | 48.79% | 7 | float64 |
| PromoInterval | 544 | 48.79% | 3 | object |

## 5. Store Coverage

Unique stores in train: 1115
Unique stores in test: 856
Unique stores in store: 1115
Train stores not in store.csv: 0
Test stores not in store.csv: 0

## 6. Duplicate Analysis

Full duplicate rows in train: 0
Duplicate (Store, Date) combinations in train: 0

## 7. Merge Train + Store

Train rows before merge: 1017209
Train rows after merge: 1017209
Rows lost: 0
Unmatched Store IDs: 0

## 8. Missing Value Analysis (Merged Train)

**CompetitionDistance**: 2642 (0.26%)
**CompetitionOpenSinceMonth**: 323348 (31.79%)
**CompetitionOpenSinceYear**: 323348 (31.79%)
**Promo2SinceWeek**: 508031 (49.94%)
> Promo2=0 count is 508031. Missingness aligns with Promo2=0.
**Promo2SinceYear**: 508031 (49.94%)
> Promo2=0 count is 508031. Missingness aligns with Promo2=0.
**PromoInterval**: 508031 (49.94%)
> Promo2=0 count is 508031. Missingness aligns with Promo2=0.

## 9. Closed Store Analysis

Closed observations: 172817 (16.99%)
Average Sales when Open=0: 0.0
Median Sales when Open=0: 0.0
Max Sales when Open=0: 0
Records where Open=0 and Sales>0: 0
Average Sales when Open=1: 6955.51

## 10. Zero Sales Analysis

Total Sales=0 records: 172871 (16.99%)
Sales=0 & Open=0: 172817
Sales=0 & Open=1: 54

## 11. Sales Distribution (Open Stores)

Mean: 6955.51
Median: 6369.0
Std Dev: 3104.21
Min: 0
Max: 41551
Skewness: 1.59

## 12. Store Performance (Open Stores)

**Top 10 Stores by Avg Sales:**
Store 817: 21757.48
Store 262: 20718.52
Store 1114: 20666.56
Store 251: 19123.07
Store 842: 18574.80
Store 513: 18179.09
Store 562: 17969.56
Store 788: 17961.91
Store 383: 17294.72
Store 756: 16574.82

**Bottom 10 Stores by Avg Sales:**
Store 307: 2703.74
Store 543: 2790.38
Store 198: 2900.60
Store 208: 2936.29
Store 841: 2972.61
Store 254: 3005.98
Store 794: 3083.81
Store 219: 3133.71
Store 210: 3193.98
Store 425: 3237.66

## 13. Store Type Analysis (Open Stores)

| StoreType   |   count |     mean |   median |     std |
|:------------|--------:|---------:|---------:|--------:|
| a           |  457077 |  6925.17 |     6285 | 3277.79 |
| b           |   15563 | 10231.4  |     9130 | 5157.19 |
| c           |  112978 |  6932.51 |     6407 | 2897.56 |
| d           |  258774 |  6822.14 |     6395 | 2556.58 |

## 14. Assortment Analysis (Open Stores)

| Assortment   |   count |    mean |   median |     std |
|:-------------|--------:|--------:|---------:|--------:|
| a            |  444909 | 6621.02 |     6082 | 2972.5  |
| b            |    8212 | 8639.35 |     8081 | 3806.01 |
| c            |  391271 | 7300.53 |     6675 | 3184.14 |

## 15. Promotion Analysis (Open Stores)

|   Promo |   count |    mean |   median |
|--------:|--------:|--------:|---------:|
|       0 |  467496 | 5929.41 |     5459 |
|       1 |  376896 | 8228.28 |     7649 |

**Promo Uplift (Association):** 38.77%

## 16. Day-of-Week Analysis (Open Stores)

|   DayOfWeek |    mean |   median |
|------------:|--------:|---------:|
|           1 | 8216.07 |     7539 |
|           2 | 7088.11 |     6502 |
|           3 | 6728.12 |     6210 |
|           4 | 6767.31 |     6246 |
|           5 | 7072.68 |     6580 |
|           6 | 5874.84 |     5425 |
|           7 | 8224.72 |     6876 |

## 17. School Holiday Analysis (Open Stores)

|   SchoolHoliday |    mean |   median |
|----------------:|--------:|---------:|
|               0 | 6896.78 |     6326 |
|               1 | 7200.18 |     6562 |

**Difference:** 4.40%

## 18. State Holiday Analysis (Open Stores)

| StateHoliday   |   count |    mean |
|:---------------|--------:|--------:|
| 0              |  843482 | 6953.52 |
| a              |     694 | 8487.47 |
| b              |     145 | 9887.89 |
| c              |      71 | 9743.75 |

## 19. Competition Analysis (Open Stores)

**Correlation (CompetitionDistance, Sales):** -0.0364

