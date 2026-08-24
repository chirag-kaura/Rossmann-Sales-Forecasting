# Business Findings & Presentation Outline (Gopi)

## Finding 1: The 'Customers' Trap
- **Data Evidence**: `Customers` is perfectly correlated with `Sales` but is missing from the 6-week future test set.
- **Business Meaning**: We cannot forecast sales by first trying to forecast customers. We must forecast sales directly from calendar and promotion features.
- **Potential Action**: Exclude `Customers` from the primary ML pipeline.

## Finding 2: Sunday/Holiday Closures Dictate Zero Sales
- **Data Evidence**: Over 99% of 0-sales days occur when `Open = 0`.
- **Business Meaning**: Store operations are the primary driver of zero revenue, not extreme lack of demand.
- **Potential Action**: Hardcode `Sales = 0` for any predicted day where `Open = 0`.

## Finding 3: The Monday Rush
- **Data Evidence**: Day 1 (Monday) has the highest average sales of any weekday.
- **Business Meaning**: Demand accumulates over the weekend closures and manifests as a rush on Monday.
- **Potential Action**: Increase staffing levels and ensure shelves are fully restocked by Monday morning.

## Finding 4: Promotions are Highly Effective
- **Data Evidence**: Significant percentage uplift in average sales on `Promo=1` days vs `Promo=0` days.
- **Business Meaning**: Marketing efforts are translating directly into increased transaction volume.
- **Potential Action**: Supply chain must be heavily aligned with the promotional calendar to prevent stockouts.

## Finding 5: December Dependency
- **Data Evidence**: Extreme spikes in total aggregate sales occur uniquely in December.
- **Business Meaning**: A large portion of annual revenue is reliant on the Christmas shopping period.
- **Potential Action**: Ensure peak warehouse capacity is available in November to stage for December.

## Finding 6: Format 'b' Dominance
- **Data Evidence**: StoreType 'b' has a significantly higher sales average than 'a', 'c', or 'd'.
- **Business Meaning**: The 'b' format is highly lucrative, potentially due to size, location, or product mix.
- **Potential Action**: Investigate what makes 'b' successful and consider remodeling 'a' stores to adopt 'b' traits.

## Finding 7: Competition Distance is Deceptive
- **Data Evidence**: Very weak linear correlation between distance to competitor and sales.
- **Business Meaning**: A competitor being close does not automatically destroy a store's sales (e.g., both might be in a high-foot-traffic mall).
- **Potential Action**: Do not over-index on competitor distance for strategic planning without local context.

## Finding 8: High Inter-Store Variance
- **Data Evidence**: Top stores average over 4x the daily sales of bottom stores.
- **Business Meaning**: "One size fits all" business rules will fail. A slow day for a top store is still busier than a peak day for a bottom store.
- **Potential Action**: Store managers must be evaluated against their specific store's forecast, not the national average.
