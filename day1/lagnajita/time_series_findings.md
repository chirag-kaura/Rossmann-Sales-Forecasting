# Time Series Findings (Lagnajita)

## Finding 1: Dataset Temporal Boundaries
- **Evidence:** Min date: 2013-01-01, Max date: 2015-07-31, Total days: 942.
- **Forecasting Implication:** We have over 2.58 years of historical data to capture annual seasonality.

## Finding 2: Weekly Seasonality is Dominant
- **Evidence:** DayOfWeek 1 (Monday) is highest (7809.04), DayOfWeek 7 (Sunday) is lowest (204.18), a difference of 3724.53%.
- **Forecasting Implication:** Day of week must be explicitly provided to the model. Sundays will pull the average down aggressively.

## Finding 3: Monthly Seasonality exists
- **Evidence:** Month 12 has highest average sales (6826.61), Month 1 is lowest (5465.40).
- **Forecasting Implication:** Important to include Month as a feature or use Fourier terms to capture annual cycles.

## Finding 4: High Autocorrelation at Lag 7
- **Evidence:** The ACF plot shows significant spikes at 7, 14, 21, and 28 days. Store 1 correlation at Lag 7 is 0.63.
- **Forecasting Implication:** Historical sales from exactly 1, 2, 3, and 4 weeks ago are strong predictors.

## Finding 5: Autocorrelation must be calculated per Store
- **Evidence:** Shifting the entire dataset by 1 day mixes data between Store X and Store Y if not grouped.
- **Forecasting Implication:** Lag and rolling features MUST be grouped by Store during feature engineering to prevent cross-store leakage.

## Finding 6: December Spikes (Holidays)
- **Evidence:** Heatmap of YearxMonth and daily aggregate plot clearly show massive spikes in December.
- **Forecasting Implication:** Features capturing proximity to Christmas or end of year will be highly valuable.

## Finding 7: Missing Dates (Gaps)
- **Evidence:** Expected days: 942, Unique days in dataset: 942. There are 0 missing days.
- **Forecasting Implication:** When creating rolling windows or lag features, missing dates must be filled with 0s or handled carefully so shift(7) actually means 7 calendar days ago, not 7 rows ago.

## Finding 8: High variance in temporal behavior between stores
- **Evidence:** The Store-Level Time Series plot demonstrates some stores fluctuate around 20k, others around 5k.
- **Forecasting Implication:** Global models need strong store-level features (e.g., target encoding of Store ID) to adjust intercepts appropriately.

## Finding 9: December Drop-offs
- **Evidence:** Sharp drops to 0 occur immediately after the December spikes (Christmas/New Year closures).
- **Forecasting Implication:** Holiday closures dictate extreme drops. Relying heavily on Lag1 during these periods will fail without StateHoliday/Open features.

## Finding 10: Rolling Statistics Smoothing
- **Evidence:** 28-day rolling average removes weekly noise and highlights macro-level trends smoothly.
- **Forecasting Implication:** Rolling means provide stable baseline expectations that tree-models can use effectively.

