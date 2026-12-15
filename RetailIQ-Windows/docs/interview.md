# Interview practice

Questions 1–30 focus on analysis and 31–50 on SQL decisions. Try the query before checking the explanation.

## Data analyst · 30 questions

**1. What is total delivered merchandise value?**

Sum order GMV once per delivered order. Freight is separate. Example from the first output row — delivered_brl = 13221498.11.

**2. How many orders were placed?**

Count all order rows before applying delivery restrictions. Example from the first output row — placed = 99441.

**3. What is the average delivered order value?**

Average order totals, since averaging item prices weights large baskets more heavily. Example from the first output row — aov = 137.0415857501191982.

**4. What is monthly sales growth?**

Use LAG on eligible months and divide the difference by the prior month. Example from the first output row — month = 2017-02 · gmv = 234223.40 · growth_pct = .

**5. What is year-over-year growth for comparable periods?**

Match the calendar month one year earlier and use only periods present in both years. Example from the first output row — month = 2018-02 · yoy_pct = 252.8414026950338900.

**6. Which month generated the highest sales?**

Rank comparable months by total delivered item value. Example from the first output row — month = 2017-11 · gmv = 987765.37 · position = 1.

**7. What is the seven-day moving average of sales?**

Use a seven-row window only when seven distinct consecutive dates exist. Example from the first output row — day = 2018-08-29 · rolling = 7958.2228571428571429.

**8. Which day of the week generates the most orders?**

Group placed orders by weekday. Month length can affect counts. Example from the first output row — weekday = 1 Mon · orders = 16196.

**9. What percentage of orders are cancelled?**

Divide the number with status canceled by all orders. Example from the first output row — cancelled_pct = 0.62851338984925734900.

**10. What is cumulative merchandise value over time?**

Sum daily sales in date order with a cumulative window. Example from the first output row — day = 2018-08-29 · running_total = 13221498.11.

**11. How many unique customers purchased?**

Count one row per stable delivered buyer. Example from the first output row — buyers = 93358.

**12. How many customers purchased more than once?**

Require at least two distinct delivered orders per buyer. Example from the first output row — repeat_buyers = 2801.

**13. What is the repeat purchase rate?**

Average the repeat-buyer indicator over all observed delivered buyers. Example from the first output row — repeat_pct = 3.00027849782557467000.

**14. Who are the highest-spending customers using anonymous IDs?**

Rank historical spend, publishing only shortened codes. These are pseudonyms. Example from the first output row — buyer_code = 4a2cd709fb8d · monetary = 13440.00 · position = 1.

**15. What is average purchase frequency?**

Average the delivered order count across active buyers. Example from the first output row — purchases = 1.03341973906896034619.

**16. What is the average time between purchases?**

Within each buyer subtract the previous purchase date. Same-day gaps are valid. Example from the first output row — mean_days = 79.1474358974358974.

**17. How many customers are new each month?**

Group each buyer’s earliest delivered purchase by its month. Example from the first output row — month = 2016-09 · new_buyers = 1.

**18. What is the monthly cohort retention rate?**

Divide active buyers by first-month buyers in the same cohort. Missing later periods require care. Example from the first output row — cohort = 2016-09 · month = 2016-09 · buyers = 1 · retention = 1.00000000000000000000.

**19. Which customers belong to high-value segments?**

Use the documented high-value and champion rules. These labels depend on recency. Example from the first output row — buyer_code = 4a2cd709fb8d · segment = High value · monetary = 13440.00.

**20. Which customers have become inactive under a defined rule?**

Measure days since last purchase relative to the snapshot. Inactivity is not permanent churn. Example from the first output row — buyer_code = 4b8ae60e4bd0 · recency = 714.

**21. Which products generate the most merchandise value?**

Sum delivered item prices by product ID. Example from the first output row — product = bb50f2e236e5eea0100680137654686c · gmv = 63560.00.

**22. Which product categories sell the most units?**

Count item lines within each translated category. Example from the first output row — category = bed_bath_table · units = 10953.

**23. Which categories have the highest average price?**

Average single-unit prices. This gives more weight to frequently sold products. Example from the first output row — category = computers · unit_price = 1098.9152763819095477.

**24. Which categories receive the lowest review scores?**

Count each rated order once per linked category and review sample sizes. Example from the first output row — category = security_and_services · score = 2.5 · rated = 2.

**25. Which products contribute most to total sales?**

Divide each product total by total delivered item value with a window sum. Example from the first output row — product = bb50f2e236e5eea0100680137654686c · share_pct = 0.48073220955140309739.

**26. What percentage of sales comes from the top 20% of products?**

Sort products by value and use the first of five equal-count groups. Example from the first output row — top_fifth_pct = 74.8247702922373295.

**27. Which categories show increasing demand?**

Compare item counts across adjacent eligible months. The query requires sales in both. Example from the first output row — category = auto · month = 2018-07 · n = 341 · prior = 295.

**28. Which products are frequently purchased together?**

Deduplicate products within each order before pairing. Check support before using lift. Example from the first output row — p = 36f60d45225e60c7da4558b070ce4b60 · q = e53e557d5a159f5aa2c5e995dfdf244b · k = 34 · support = 0.00035241194883807707 · confidence = 0.30909090909090909091 · lift = 193.6394332939787485.

**29. What is the median product price?**

Use percentile_cont for the median of the full item-price distribution. Example from the first output row — median = 74.9.

**30. Which products have the highest freight-to-price ratio?**

Divide total product freight by total item price with a zero guard. Example from the first output row — product = 8a3254bee785a526d548a81a9bc3c9be · ratio = 23.0431372549019608.

## SQL · 20 questions

**31. Which states generate the most sales?**

Group order-level merchandise by customer state. Example from the first output row — state = SP · sales = 5067633.16.

**32. Which cities have the most customers?**

Count distinct buyers within state and city to distinguish names shared across states. Example from the first output row — state = SP · city = Sao Paulo · buyers = 14528.

**33. Which regions have the highest average order value?**

Average order value within each state. Inspect sample size as well. Example from the first output row — state = PB · aov = 217.7694777562862669.

**34. Which regions experience the longest delivery times?**

Compute mean delivery time from valid timestamps by state. Example from the first output row — state = RR · mean_days = 29.3875460140018.

**35. Which states have the highest freight charges?**

Check both total and average freight to separate scale from intensity. Example from the first output row — state = SP · total = 702069.99 · per_order = 17.3346334658403496.

**36. What is the average delivery duration?**

Use the elapsed duration from purchase to recorded arrival, excluding invalid intervals. Example from the first output row — days = 12.558217098051948 · eligible = 96470.

**37. What percentage of orders arrive late?**

Only eligible delivered orders with valid date comparisons enter the denominator. Example from the first output row — late_pct = 6.77309007981755986300 · eligible = 96470.

**38. Which sellers deliver the most orders?**

Count distinct delivered orders linked to a seller. Example from the first output row — seller = 6560211a19b47992c3666cc44a7e94c0 · orders = 1819.

**39. Which sellers receive the best reviews?**

Average rated order scores once per seller and order, requiring ten ratings. Example from the first output row — seller = 48efc9d94a9834137efd9ea76b065a38 · mean_rating = 5.0 · rated = 33.

**40. Which sellers have high cancellation rates?**

Count cancellations among orders linked to each seller. Orders without item lines cannot be attributed. Example from the first output row — seller = 81783131d2a97c8d44d406a4be81b5d9 · linked = 13 · canceled_pct = 38.46153846153846153800.

**41. What is the relationship between delays and review scores?**

Group order-level scores by late indicator. This measures association only. Example from the first output row — late = 0 · mean_rating = 4.290589164793965 · rated = 89443.

**42. Which sellers have the longest processing times?**

Use purchase-to-dispatch time for associated orders with a minimum of ten valid observations. Example from the first output row — seller = ecccfa2bb93b34a3bf033cc5d1dcdc69 · avg_days = 22.680988618827158 · eligible = 12.

**43. What is the typical dispatch-to-delivery duration?**

Use median carrier-to-customer time to reduce the effect of extreme delays. Example from the first output row — median_transit_days = 7.100312499999999.

**44. Which payment method is most common?**

Count payment records for each method. One order may contribute multiple records. Example from the first output row — method = credit_card · payments = 76795.

**45. What is the average payment value by payment method?**

Average payment amounts within a method. A payment can be just part of an order. Example from the first output row — method = credit_card · mean_payment = 163.3190206393645420.

**46. How do installment counts relate to order value?**

Collapse payments to maximum installments per order before averaging basket value. Example from the first output row — installments = 0 · mean_basket = 64.6400000000000000 · orders = 2.

**47. What is the average customer review score?**

Average valid review records rather than filling missing reviews with zero. Example from the first output row — mean_rating = 4.0864206240425703.

**48. What percentage of reviews are negative?**

Count reviews scoring one or two over all valid review records. Example from the first output row — negative_pct = 14.68898653551560106400.

**49. Which categories show declining satisfaction?**

Compare adjacent eligible months with ten rated orders per category in each. Example from the first output row — category = home_appliances_2 · month = 2018-07 · score = 4.136363636363637 · prior = 4.722222222222222 · n = 22.

**50. How do customer ratings change over time?**

Group individual reviews by linked purchase month. Creation-month trends answer a different question. Example from the first output row — month = 2016-09 · mean_rating = 1.00000000000000000000 · reviews = 4.

## Python · 15 questions

**51. Why parse dates explicitly?**

Invalid values become missing dates that can be audited.

**52. Why read ZIP prefixes as text?**

Numeric conversion can remove leading zeros.

**53. What does validate=m:1 check?**

Each left row can match at most one right key.

**54. Why aggregate before joining?**

Independent one-to-many joins multiply rows and inflate sums.

**55. How are negative durations handled?**

Preserve the source and exclude that duration from its metric.

**56. What is a useful assertion?**

Compare summed item prices with order merchandise totals.

**57. Why use a seed?**

It reproduces the sample input and helps isolate changes.

**58. Why Parquet?**

It stores column types and compresses repetitive values.

**59. Why use pathlib?**

The same code builds paths across operating systems.

**60. When should data be cached?**

Reuse validated tables until their refresh timestamp changes.

**61. What is idempotency?**

A repeated run on unchanged inputs produces unchanged business totals.

**62. How do you test duplicates?**

Add a second payment and review to a known two-line order.

**63. Why use log1p?**

It compresses skewed magnitudes and accepts zero.

**64. What does groupby do?**

It partitions rows by a key before an aggregation or transformation.

**65. How do you avoid unsafe model loading?**

Read the evaluation exports and retrain locally. Never unpickle an unknown file.

## Power BI · 10 questions

**66. What is a measure?**

A calculation evaluated in the current filter context.

**67. Why have a calendar?**

It supplies contiguous dates for time comparisons.

**68. Why use single-direction filters?**

They limit unintended interactions between child facts.

**69. What does DIVIDE do?**

It returns a blank by default when dividing by zero.

**70. What is the correct basket denominator?**

Distinct participating delivered orders.

**71. Why avoid direct item-to-payment links?**

Both tables can have several rows per order.

**72. How do you validate Power BI?**

Reconcile the June and July figures against the SQL output.

**73. Why use a bookmark?**

Save the default slicer state for a reset action.

**74. What does drill-through achieve?**

It preserves a chosen context on a detail page.

**75. What is Power Query for?**

Repeatable loading and type conversion before model calculations.

## Machine learning · 10 questions

**76. Why split by time?**

A future label must never train a historical prediction.

**77. What is the naive forecast?**

Use last week’s total as the next estimate.

**78. What does MAE measure?**

Typical absolute error in BRL.

**79. Why compare WAPE?**

It expresses total absolute error relative to sales.

**80. Why scale RFM?**

Otherwise monetary magnitude can dominate Euclidean distance.

**81. What does silhouette indicate?**

Relative within-group cohesion and separation.

**82. Why avoid accuracy alone?**

Most orders are on time, so a trivial prediction can score highly.

**83. What is precision?**

The share of flagged orders that were late.

**84. What is recall?**

The share of actual delays that were flagged.

**85. Why avoid automated warnings?**

Only about one in twenty logistic alerts was correct in the holdout.

## Viva · 10 questions

**86. What is RetailIQ?**

A local marketplace analytics project built from nine Olist files.

**87. What was the main result?**

July sales increased while daily orders fell.

**88. What is the scope of the currency measure?**

Brazilian reais of item value, excluding freight.

**89. Why exclude August from the comparison?**

Thin final activity makes full-month comparability uncertain.

**90. How do you define a returning buyer?**

A stable buyer ID with two or more delivered orders in scope.

**91. What is missing for profit?**

Verified costs, fees and refunds.

**92. What limitations affect review analysis?**

Voluntary participation and mixed-seller orders complicate attribution.

**93. How would you update it?**

Replace the original extracts, rerun the pipeline and check reconciliation.

**94. What runs without AWS?**

The browser explorer, Streamlit app and all local analytical work.

**95. What should happen next?**

Test a targeted service change against a comparable control group.