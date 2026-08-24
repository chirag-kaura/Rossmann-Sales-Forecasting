# Customer Feature Decision

**Decision:** DO NOT USE `Customers` feature in final models.

**Reasoning:** The `Customers` feature is present in `train.csv` but entirely missing in `test.csv`. In a real-world production forecasting scenario, we do not know how many customers will walk into the store tomorrow before the day actually happens. Using it would cause model failure during inference.

**Exploratory Status:** It may be used for Exploratory Data Analysis (EDA) to understand foot-traffic trends, but it must be dropped from the primary feature pipeline.
