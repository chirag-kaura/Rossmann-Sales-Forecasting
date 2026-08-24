# Dataset -> Business Mapping

| Dataset Feature | Business Meaning | Business Question | Modeling Relevance |
|---|---|---|---|
| Store | Unique store identifier | Which store is this? | Key grouping variable; captures store-specific intercepts. |
| DayOfWeek | Day of the week (1-7) | Is it a Monday rush or a slow Saturday? | Captures weekly seasonality (H2). |
| Date | Calendar date | When did this happen? | Used to derive Month, Year, and time-series lags. |
| Sales | Daily revenue (TARGET) | How much did we sell? | Target variable. |
| Customers | Daily foot traffic | How many people walked in? | Explanatory only (Cannot be used in final model). |
| Open | Store open status | Was the store open? | Crucial override: if Open=0, Sales=0. |
| Promo | Local promotion active | Did we run a sale today? | Strong predictor of demand spikes. |
| StateHoliday | State holiday status | Is it a public holiday? | Explains store closures and pre-holiday spikes. |
| SchoolHoliday | Public school closure | Are kids out of school? | Shifts foot traffic patterns. |
| StoreType | Store model/layout | Is this a flagship or standard store? | Captures baseline volume differences. |
| Assortment | Product variety level | Do we sell everything here? | Captures revenue capacity. |
| CompetitionDistance | Distance to nearest rival | Is there a competitor next door? | Weakly captures market saturation. |
