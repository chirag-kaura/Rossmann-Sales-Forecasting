# Business Constraints & Use Cases

## Business Constraints
- **Customers unavailable in test**: We cannot rely on foot traffic (`Customers`) to predict future sales, as it is unknown in advance.
- **Closed stores**: A store being closed (`Open=0`) is an absolute constraint. Sales must equal 0 on these days.
- **Time-dependent forecasting**: Models must not leak future information (e.g., using a 7-day centered rolling average) because in a real business scenario, tomorrow's sales haven't happened yet.
- **Store heterogeneity**: Global models will struggle unless `Store` is properly encoded, due to massive differences in baseline sales across the 1,115 stores.
- **Competition information**: Distance is missing for some stores and the linear relationship with sales is weak, requiring non-linear modeling.

## Business Use Cases
Accurate forecasts translate directly into business actions:
- **Inventory**: Ordering precise quantities of perishables based on expected demand to minimize waste.
- **Staffing**: Scheduling extra cashiers on days predicted to have promotional spikes or Monday rushes.
- **Promotion**: Adjusting the supply chain logistics in advance of a planned Promo=1 week.
- **Store operations**: Determining optimal cleaning or restocking times (e.g., Sunday when Closed).
- **Management planning**: Adjusting quarterly financial targets based on projected 6-week revenues.

## Business Decision Framework
```text
Forecast (Model Output)
   |
   v
Expected Demand (Sales Volume)
   |
   v
Business Decision
   ├── Inventory (Order quantities)
   ├── Staffing (Cashier schedules)
   ├── Promotion (Marketing budget allocation)
   └── Operations (Logistics and routing)
```
