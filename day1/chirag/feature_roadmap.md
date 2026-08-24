# Feature Roadmap

## Store Features [SAFE]
- Store ID (Categorical)
- StoreType (Categorical)
- Assortment (Categorical)

## Calendar Features [SAFE]
- DayOfWeek, Day, Month, Year
- WeekOfYear, Quarter
- IsWeekend

## Promotion Features [SAFE]
- Promo (Active/Inactive)
- Promo2 (Active/Inactive)
- Promo2 duration (Weeks/Months since start)

## Holiday Features [SAFE]
- StateHoliday
- SchoolHoliday
- Days until next holiday (REQUIRES VALIDATION)

## Competition Features [SAFE]
- CompetitionDistance
- Competition duration (Months since opened)

## Historical / Lag Features [POTENTIAL LEAKAGE]
- Lag 7, 14, 21, 28 (MUST be grouped by store)
- Rolling Means 7, 14, 28 (MUST be grouped by store and shifted)
- **WARNING:** Do not use centered rolling means. Do not use future sales.
