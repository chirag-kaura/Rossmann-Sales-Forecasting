# Business Hypotheses & KPIs

## Business KPIs
- **Total Sales**: The aggregate revenue generated across all stores. Used for high-level financial tracking.
- **Average Daily Sales**: Total sales divided by the number of open days. Indicates general daily performance.
- **Average Store Sales**: Total sales divided by the number of stores. Useful for comparing store formats.
- **Promotion Uplift**: The percentage difference in average sales when a promotion is active vs. inactive.
- **Forecast Error**: The absolute difference between predicted sales and actual sales.
- **RMSPE (Root Mean Square Percentage Error)**: The primary evaluation metric for this project. It measures the relative error of the forecast, meaning an error of $100 on a $1000 day is penalized the same as a $10 error on a $100 day.

## Business Hypotheses

| Hypothesis | Variables | Expected Relationship | Evidence from Hemanth/Lagnajita | Status |
|---|---|---|---|---|
| H1: Promotions affect sales. | Promo | Promo=1 yields higher sales. | Hemanth found a significant percentage uplift when Promo=1 vs Promo=0. | SUPPORTED |
| H2: Weekday affects sales. | DayOfWeek | Early weekdays (Mondays) have higher sales. | Lagnajita/Hemanth found Monday (Day 1) has the highest average sales, dropping steadily through the week. | SUPPORTED |
| H3: StoreType affects sales. | StoreType | Different formats yield different volumes. | Hemanth found StoreType 'b' has significantly higher average sales than 'a'. | SUPPORTED |
| H4: Assortment affects sales. | Assortment | Larger assortments yield higher sales. | Hemanth's charts show visible differences in median sales across assortment levels. | SUPPORTED |
| H5: Competition affects sales. | CompetitionDistance | Closer competition lowers sales. | Hemanth found a very weak correlation. Relationship is not strictly linear. | INCONCLUSIVE |
| H6: Holidays affect sales. | StateHoliday, Open | Holidays reduce overall sales but may spike adjacent days. | Hemanth found Open=0 strictly dictates 0 sales (holidays), but Lagnajita found massive spikes right before Christmas. | SUPPORTED |
| H7: School holidays affect sales. | SchoolHoliday | School holidays change demand patterns. | Hemanth noted a percentage difference during school holidays. | SUPPORTED |
| H8: Seasonality affects sales. | Month, Year | Sales spike in December. | Lagnajita's year-month heatmaps show massive consistent spikes in December. | SUPPORTED |
| H9: Historical sales improve forecasting. | Lag 7, 14, Sales | Past sales strongly predict future sales. | Lagnajita's ACF plots show massive autocorrelation at Lags 7, 14, 21, and 28. | SUPPORTED |
| H10: Stores have heterogeneous demand patterns. | Store | Intercepts vary massively. | Lagnajita's store-level plots show some stores averaging 20k and others 5k. | SUPPORTED |
