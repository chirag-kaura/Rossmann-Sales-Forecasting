# Initial Modeling Roadmap

## Candidate Models
- **Baseline:** Store + DayOfWeek historical mean.
- **Linear Regression:** Good for capturing basic trend, requires heavy feature engineering (e.g. one-hot encoding).
- **Random Forest:** Handles non-linear relationships well, resistant to outliers.
- **XGBoost:** Powerful gradient boosting, highly competitive for tabular forecasting.
- **LightGBM / CatBoost:** Efficient tree models that handle categorical variables extremely well.

## Potential Advanced Methods
- **Time-Series Models (ARIMA, Prophet):** Useful for univariate store-level forecasting, but hard to scale globally across 1,115 stores.
- **Ensemble Methods:** Blending XGBoost, LightGBM, and Deep Learning (Embeddings) to minimize RMSPE.

> **Note:** Hyperparameter tuning will not be executed on Day 1. The focus is on robust feature engineering and validation.
