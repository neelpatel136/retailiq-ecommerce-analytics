# Data contract and audit guide

Read data/processed/olist/dictionary.csv for source types and missing counts. quality.csv reports raw and deduplicated rows plus checksums. The source remains unchanged. Rejected input goes to reject_*.csv. Null delivery dates can reflect order status. Null text is not negative feedback. No extreme prices are discarded based solely on size.

## Row definitions

- orders and fact_delivery use one row per order_id. Customer_id links the source order to its buyer. The output buyer is customer_unique_id. City and state describe that purchase. Median coordinates per ZIP prefix reduce one-to-many joins. They are approximate.
- items uses order_id and line. One line represents one unit. Product maps to a translated category where possible. Use the original category as fallback, then unknown. Seller and product are anonymous IDs.
- payments uses order_id and seq. Amount is paid value for the payment record. It can include freight. Reviews retain multiple records per order. The order rating averages available scores. A missing rating is excluded from averages.
- customers contains delivered buyers only. monthly summarizes delivered purchases. PostgreSQL publishes dimensional views over the denormalized facts. Raw CSV and staging frames live in files and memory. The raw and staging database namespaces are reserved.
- orders.gmv is the sum of linked item prices. Filter status to delivered for headline sales. Orders with no items have zero recorded item value. Unmatched delivered items require investigation. Each child is aggregated by order before joining. Never add an order value once per item.

## KPI dictionary

Counts use distinct orders unless indicated. All rates divide by eligible records. Undefined ratios are blank. All amounts are BRL. The website uses the full snapshot unless filtered. The overview uses February 2017 through July 2018 for Olist and 2023–24 for demo. The source has a thin start and an abrupt decline at the end. Avoid partial comparisons.

| Measure | Calculation |
|---|---|
| Placed, delivered, cancelled | All orders, delivered status and canceled status respectively. Cancellation share uses all placed. |
| Delivered sales, basket, unit price | Sum delivered prices. Divide by delivered orders for basket or lines for unit price. |
| Change | Current minus prior sales. Growth divides change by prior nonzero sales for calendar month or prior-year month. |
| Split | Order difference times old basket plus new orders times basket difference. The interaction goes to the basket term. |
| Freight, payment | Sum freight per item or amount per payment independently. Neither is added to merchandise. |
| Customers | Unique buyers. First observed purchase defines acquisition. Repeat buyers have two or more delivered orders. Repeat share divides by all delivered buyers in scope. |
| Frequency and value | Delivered orders or delivered merchandise divided by unique buyers. Lifetime spend here means observed history only. Predictive CLV is deferred because repeat activity is sparse. |
| Cohort | Buyers active in an age month divided by first-month buyers. Future periods are unobserved. Sparse cells in the original SQL output have no active row. |
| Delivery | Elapsed purchase to arrival in 24-hour days. Processing ends at carrier handoff. Transit starts there. Late means arrival date after the promised date. On-time share is one minus late share. |
| Ratings | Mean of 1–5 review records, negative share counts 1–2 over all reviews. Delivery comparison uses each rated order once. |
| Seller and category | Sum delivered item prices per group. Count distinct linked orders. Multi-seller baskets overlap. Cancellation and ratings describe associated orders, not responsibility. |
| Basket pairs | Support is joint orders over all delivered orders. Confidence divides joint count by first product orders. Lift divides confidence by second-product prevalence. |

## Models and limits

RFM uses the day after the latest delivered purchase as reference. First assign over 365 days to Inactive. Repeat buyers over 180 days become At risk. Remaining top-decile spenders with repeat purchases are Champions. Other repeats are Loyal. Other top-decile buyers are High value. Within 60 days the rest are New, otherwise Occasional. These are descriptive rules. Filters recalculate the groups locally.

K-means tests k=2 through 5 on standardized log1p recency, frequency and spend. The highest sampled silhouette selected k=2. Its groups largely track frequency. The elbow and cluster profiles are in models/olist. Treat them as descriptive.

Weekly sales are Sunday-ending sums. Discard the first and last boundary weeks. Use one-step predictions using earlier weeks only. Compare previous week, four-week mean and exponential smoothing with alpha 0.35 on the last 12 weeks. Report mean absolute error, root mean squared error, absolute error over total sales and mean percentage error excluding zero actuals. Model selection uses the evaluation window and may be optimistic. The band uses the earlier 90th percentile absolute error. It does not guarantee coverage. This historical backtest assumes final delivery status is known and cannot be used unchanged for live forecasting.

Delivery risk uses purchase-time merchandise, freight, item count, promised days and weekday. Train only on deliveries known before the chronological 80% cutoff. Evaluate on later purchases with observed outcomes. Matrix order is TN, FP, FN, TP. AUC measures ranking. Low precision makes alerts costly. No revenue, profit, causal impact, inventory or modern market demand can be inferred from these historical data alone.
