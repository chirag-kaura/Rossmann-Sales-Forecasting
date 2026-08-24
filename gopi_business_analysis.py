import os

# Create directory
os.makedirs('day1/gopi', exist_ok=True)

# 1 & 2. Business Understanding
with open('day1/gopi/business_understanding.md', 'w', encoding='utf-8') as f:
    f.write("# Business Understanding\n\n")
    f.write("## 1. Business Problem\n")
    f.write("Rossmann operates 1,115 drug stores across multiple European countries and needs to predict 6-week daily sales for each store. Currently, store managers predict their own daily sales based on circumstances, which leads to varying degrees of accuracy. The problem is that without a centralized, highly accurate forecasting model, Rossmann faces inefficiencies in supply chain management, staffing, and revenue optimization.\n\n")
    f.write("## 2. Business Objective\n")
    f.write("The objective is to accurately forecast daily store-level sales to support:\n")
    f.write("- **Inventory planning**: Minimizing stockouts and overstock by anticipating demand.\n")
    f.write("- **Workforce planning**: Ensuring the right number of staff is scheduled for busy vs. slow days.\n")
    f.write("- **Promotion planning**: Understanding baseline sales to measure the true ROI of promotional campaigns.\n")
    f.write("- **Operational planning**: Managing logistics and delivery schedules effectively.\n")
    f.write("- **Management decision-making**: Providing regional managers with reliable revenue expectations.\n")

# 3. Stakeholder Analysis
with open('day1/gopi/stakeholder_analysis.md', 'w', encoding='utf-8') as f:
    f.write("# Stakeholder Analysis\n\n")
    f.write("| Stakeholder | Decision | Required Information | How Forecasting Helps |\n")
    f.write("|---|---|---|---|\n")
    f.write("| Store Manager | Daily staffing & local inventory | Expected daily foot traffic/sales | Prevents understaffing on busy days (Mondays) and reduces idle time on slow days. |\n")
    f.write("| Supply Chain | Warehouse dispatching & route planning | Expected store-level demand 6 weeks out | Optimizes delivery schedules and warehouse inventory levels. |\n")
    f.write("| Marketing | Promotion scheduling | Baseline vs Promotional expected sales | Evaluates if running a promotion generates enough uplift to cover costs. |\n")
    f.write("| Operations | Store hours and holiday schedules | Expected sales on holidays/weekends | Helps determine if keeping a store open on a Sunday or holiday is profitable. |\n")
    f.write("| Regional Manager | Resource allocation | Aggregated store forecasts | Identifies underperforming stores relative to their forecasts for targeted intervention. |\n")
    f.write("| Senior Management | Financial forecasting | Total aggregate expected revenue | Provides visibility into quarterly financial targets. |\n")
    f.write("| Data Science Team | Model deployment & monitoring | Forecast accuracy (RMSPE) | Drives model retraining and feature engineering efforts. |\n")

# 4 & 5. Business Hypotheses
with open('day1/gopi/business_hypotheses.md', 'w', encoding='utf-8') as f:
    f.write("# Business Hypotheses & KPIs\n\n")
    f.write("## Business KPIs\n")
    f.write("- **Total Sales**: The aggregate revenue generated across all stores. Used for high-level financial tracking.\n")
    f.write("- **Average Daily Sales**: Total sales divided by the number of open days. Indicates general daily performance.\n")
    f.write("- **Average Store Sales**: Total sales divided by the number of stores. Useful for comparing store formats.\n")
    f.write("- **Promotion Uplift**: The percentage difference in average sales when a promotion is active vs. inactive.\n")
    f.write("- **Forecast Error**: The absolute difference between predicted sales and actual sales.\n")
    f.write("- **RMSPE (Root Mean Square Percentage Error)**: The primary evaluation metric for this project. It measures the relative error of the forecast, meaning an error of $100 on a $1000 day is penalized the same as a $10 error on a $100 day.\n\n")
    
    f.write("## Business Hypotheses\n\n")
    f.write("| Hypothesis | Variables | Expected Relationship | Evidence from Hemanth/Lagnajita | Status |\n")
    f.write("|---|---|---|---|---|\n")
    f.write("| H1: Promotions affect sales. | Promo | Promo=1 yields higher sales. | Hemanth found a significant percentage uplift when Promo=1 vs Promo=0. | SUPPORTED |\n")
    f.write("| H2: Weekday affects sales. | DayOfWeek | Early weekdays (Mondays) have higher sales. | Lagnajita/Hemanth found Monday (Day 1) has the highest average sales, dropping steadily through the week. | SUPPORTED |\n")
    f.write("| H3: StoreType affects sales. | StoreType | Different formats yield different volumes. | Hemanth found StoreType 'b' has significantly higher average sales than 'a'. | SUPPORTED |\n")
    f.write("| H4: Assortment affects sales. | Assortment | Larger assortments yield higher sales. | Hemanth's charts show visible differences in median sales across assortment levels. | SUPPORTED |\n")
    f.write("| H5: Competition affects sales. | CompetitionDistance | Closer competition lowers sales. | Hemanth found a very weak correlation. Relationship is not strictly linear. | INCONCLUSIVE |\n")
    f.write("| H6: Holidays affect sales. | StateHoliday, Open | Holidays reduce overall sales but may spike adjacent days. | Hemanth found Open=0 strictly dictates 0 sales (holidays), but Lagnajita found massive spikes right before Christmas. | SUPPORTED |\n")
    f.write("| H7: School holidays affect sales. | SchoolHoliday | School holidays change demand patterns. | Hemanth noted a percentage difference during school holidays. | SUPPORTED |\n")
    f.write("| H8: Seasonality affects sales. | Month, Year | Sales spike in December. | Lagnajita's year-month heatmaps show massive consistent spikes in December. | SUPPORTED |\n")
    f.write("| H9: Historical sales improve forecasting. | Lag 7, 14, Sales | Past sales strongly predict future sales. | Lagnajita's ACF plots show massive autocorrelation at Lags 7, 14, 21, and 28. | SUPPORTED |\n")
    f.write("| H10: Stores have heterogeneous demand patterns. | Store | Intercepts vary massively. | Lagnajita's store-level plots show some stores averaging 20k and others 5k. | SUPPORTED |\n")

# 6. Dataset to Business Mapping
with open('day1/gopi/dataset_business_mapping.md', 'w', encoding='utf-8') as f:
    f.write("# Dataset -> Business Mapping\n\n")
    f.write("| Dataset Feature | Business Meaning | Business Question | Modeling Relevance |\n")
    f.write("|---|---|---|---|\n")
    f.write("| Store | Unique store identifier | Which store is this? | Key grouping variable; captures store-specific intercepts. |\n")
    f.write("| DayOfWeek | Day of the week (1-7) | Is it a Monday rush or a slow Saturday? | Captures weekly seasonality (H2). |\n")
    f.write("| Date | Calendar date | When did this happen? | Used to derive Month, Year, and time-series lags. |\n")
    f.write("| Sales | Daily revenue (TARGET) | How much did we sell? | Target variable. |\n")
    f.write("| Customers | Daily foot traffic | How many people walked in? | Explanatory only (Cannot be used in final model). |\n")
    f.write("| Open | Store open status | Was the store open? | Crucial override: if Open=0, Sales=0. |\n")
    f.write("| Promo | Local promotion active | Did we run a sale today? | Strong predictor of demand spikes. |\n")
    f.write("| StateHoliday | State holiday status | Is it a public holiday? | Explains store closures and pre-holiday spikes. |\n")
    f.write("| SchoolHoliday | Public school closure | Are kids out of school? | Shifts foot traffic patterns. |\n")
    f.write("| StoreType | Store model/layout | Is this a flagship or standard store? | Captures baseline volume differences. |\n")
    f.write("| Assortment | Product variety level | Do we sell everything here? | Captures revenue capacity. |\n")
    f.write("| CompetitionDistance | Distance to nearest rival | Is there a competitor next door? | Weakly captures market saturation. |\n")

# 7 & 8 & 9. Business Recommendations (Constraints, Use Cases, Framework)
with open('day1/gopi/business_recommendations.md', 'w', encoding='utf-8') as f:
    f.write("# Business Constraints & Use Cases\n\n")
    f.write("## Business Constraints\n")
    f.write("- **Customers unavailable in test**: We cannot rely on foot traffic (`Customers`) to predict future sales, as it is unknown in advance.\n")
    f.write("- **Closed stores**: A store being closed (`Open=0`) is an absolute constraint. Sales must equal 0 on these days.\n")
    f.write("- **Time-dependent forecasting**: Models must not leak future information (e.g., using a 7-day centered rolling average) because in a real business scenario, tomorrow's sales haven't happened yet.\n")
    f.write("- **Store heterogeneity**: Global models will struggle unless `Store` is properly encoded, due to massive differences in baseline sales across the 1,115 stores.\n")
    f.write("- **Competition information**: Distance is missing for some stores and the linear relationship with sales is weak, requiring non-linear modeling.\n\n")
    
    f.write("## Business Use Cases\n")
    f.write("Accurate forecasts translate directly into business actions:\n")
    f.write("- **Inventory**: Ordering precise quantities of perishables based on expected demand to minimize waste.\n")
    f.write("- **Staffing**: Scheduling extra cashiers on days predicted to have promotional spikes or Monday rushes.\n")
    f.write("- **Promotion**: Adjusting the supply chain logistics in advance of a planned Promo=1 week.\n")
    f.write("- **Store operations**: Determining optimal cleaning or restocking times (e.g., Sunday when Closed).\n")
    f.write("- **Management planning**: Adjusting quarterly financial targets based on projected 6-week revenues.\n\n")
    
    f.write("## Business Decision Framework\n")
    f.write("```text\n")
    f.write("Forecast (Model Output)\n")
    f.write("   |\n")
    f.write("   v\n")
    f.write("Expected Demand (Sales Volume)\n")
    f.write("   |\n")
    f.write("   v\n")
    f.write("Business Decision\n")
    f.write("   ├── Inventory (Order quantities)\n")
    f.write("   ├── Staffing (Cashier schedules)\n")
    f.write("   ├── Promotion (Marketing budget allocation)\n")
    f.write("   └── Operations (Logistics and routing)\n")
    f.write("```\n")

# 10. Gopi Findings (Presentation Outline format)
with open('day1/gopi/presentation_outline.md', 'w', encoding='utf-8') as f:
    f.write("# Business Findings & Presentation Outline (Gopi)\n\n")
    
    f.write("## Finding 1: The 'Customers' Trap\n")
    f.write("- **Data Evidence**: `Customers` is perfectly correlated with `Sales` but is missing from the 6-week future test set.\n")
    f.write("- **Business Meaning**: We cannot forecast sales by first trying to forecast customers. We must forecast sales directly from calendar and promotion features.\n")
    f.write("- **Potential Action**: Exclude `Customers` from the primary ML pipeline.\n\n")
    
    f.write("## Finding 2: Sunday/Holiday Closures Dictate Zero Sales\n")
    f.write("- **Data Evidence**: Over 99% of 0-sales days occur when `Open = 0`.\n")
    f.write("- **Business Meaning**: Store operations are the primary driver of zero revenue, not extreme lack of demand.\n")
    f.write("- **Potential Action**: Hardcode `Sales = 0` for any predicted day where `Open = 0`.\n\n")
    
    f.write("## Finding 3: The Monday Rush\n")
    f.write("- **Data Evidence**: Day 1 (Monday) has the highest average sales of any weekday.\n")
    f.write("- **Business Meaning**: Demand accumulates over the weekend closures and manifests as a rush on Monday.\n")
    f.write("- **Potential Action**: Increase staffing levels and ensure shelves are fully restocked by Monday morning.\n\n")
    
    f.write("## Finding 4: Promotions are Highly Effective\n")
    f.write("- **Data Evidence**: Significant percentage uplift in average sales on `Promo=1` days vs `Promo=0` days.\n")
    f.write("- **Business Meaning**: Marketing efforts are translating directly into increased transaction volume.\n")
    f.write("- **Potential Action**: Supply chain must be heavily aligned with the promotional calendar to prevent stockouts.\n\n")
    
    f.write("## Finding 5: December Dependency\n")
    f.write("- **Data Evidence**: Extreme spikes in total aggregate sales occur uniquely in December.\n")
    f.write("- **Business Meaning**: A large portion of annual revenue is reliant on the Christmas shopping period.\n")
    f.write("- **Potential Action**: Ensure peak warehouse capacity is available in November to stage for December.\n\n")
    
    f.write("## Finding 6: Format 'b' Dominance\n")
    f.write("- **Data Evidence**: StoreType 'b' has a significantly higher sales average than 'a', 'c', or 'd'.\n")
    f.write("- **Business Meaning**: The 'b' format is highly lucrative, potentially due to size, location, or product mix.\n")
    f.write("- **Potential Action**: Investigate what makes 'b' successful and consider remodeling 'a' stores to adopt 'b' traits.\n\n")
    
    f.write("## Finding 7: Competition Distance is Deceptive\n")
    f.write("- **Data Evidence**: Very weak linear correlation between distance to competitor and sales.\n")
    f.write("- **Business Meaning**: A competitor being close does not automatically destroy a store's sales (e.g., both might be in a high-foot-traffic mall).\n")
    f.write("- **Potential Action**: Do not over-index on competitor distance for strategic planning without local context.\n\n")
    
    f.write("## Finding 8: High Inter-Store Variance\n")
    f.write("- **Data Evidence**: Top stores average over 4x the daily sales of bottom stores.\n")
    f.write("- **Business Meaning**: \"One size fits all\" business rules will fail. A slow day for a top store is still busier than a peak day for a bottom store.\n")
    f.write("- **Potential Action**: Store managers must be evaluated against their specific store's forecast, not the national average.\n")

print("Gopi phase completed.")
