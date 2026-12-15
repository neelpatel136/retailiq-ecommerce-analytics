# Query guide

Each file sets the PostgreSQL search path. Output samples contain up to 25 rows. See docs/methods.md for scope and attribution limits.

## 01   What is total delivered merchandise value?

Sum order GMV once per delivered order. Freight is separate.

delivered_brl = 13221498.11

[Query](../sql/business_queries/01.sql) · [Result](../reports/olist/sql/01.csv)

## 02   How many orders were placed?

Count all order rows before applying delivery restrictions.

placed = 99441

[Query](../sql/business_queries/02.sql) · [Result](../reports/olist/sql/02.csv)

## 03   What is the average delivered order value?

Average order totals, since averaging item prices weights large baskets more heavily.

aov = 137.0415857501191982

[Query](../sql/business_queries/03.sql) · [Result](../reports/olist/sql/03.csv)

## 04   What is monthly sales growth?

Use LAG on eligible months and divide the difference by the prior month.

month = 2017-02 · gmv = 234223.40 · growth_pct = 

[Query](../sql/business_queries/04.sql) · [Result](../reports/olist/sql/04.csv)

## 05   What is year-over-year growth for comparable periods?

Match the calendar month one year earlier and use only periods present in both years.

month = 2018-02 · yoy_pct = 252.8414026950338900

[Query](../sql/business_queries/05.sql) · [Result](../reports/olist/sql/05.csv)

## 06   Which month generated the highest sales?

Rank comparable months by total delivered item value.

month = 2017-11 · gmv = 987765.37 · position = 1

[Query](../sql/business_queries/06.sql) · [Result](../reports/olist/sql/06.csv)

## 07   What is the seven-day moving average of sales?

Use a seven-row window only when seven distinct consecutive dates exist.

day = 2018-08-29 · rolling = 7958.2228571428571429

[Query](../sql/business_queries/07.sql) · [Result](../reports/olist/sql/07.csv)

## 08   Which day of the week generates the most orders?

Group placed orders by weekday. Month length can affect counts.

weekday = 1 Mon · orders = 16196

[Query](../sql/business_queries/08.sql) · [Result](../reports/olist/sql/08.csv)

## 09   What percentage of orders are cancelled?

Divide the number with status canceled by all orders.

cancelled_pct = 0.62851338984925734900

[Query](../sql/business_queries/09.sql) · [Result](../reports/olist/sql/09.csv)

## 10   What is cumulative merchandise value over time?

Sum daily sales in date order with a cumulative window.

day = 2018-08-29 · running_total = 13221498.11

[Query](../sql/business_queries/10.sql) · [Result](../reports/olist/sql/10.csv)

## 11   How many unique customers purchased?

Count one row per stable delivered buyer.

buyers = 93358

[Query](../sql/business_queries/11.sql) · [Result](../reports/olist/sql/11.csv)

## 12   How many customers purchased more than once?

Require at least two distinct delivered orders per buyer.

repeat_buyers = 2801

[Query](../sql/business_queries/12.sql) · [Result](../reports/olist/sql/12.csv)

## 13   What is the repeat purchase rate?

Average the repeat-buyer indicator over all observed delivered buyers.

repeat_pct = 3.00027849782557467000

[Query](../sql/business_queries/13.sql) · [Result](../reports/olist/sql/13.csv)

## 14   Who are the highest-spending customers using anonymous IDs?

Rank historical spend, publishing only shortened codes. These are pseudonyms.

buyer_code = 4a2cd709fb8d · monetary = 13440.00 · position = 1

[Query](../sql/business_queries/14.sql) · [Result](../reports/olist/sql/14.csv)

## 15   What is average purchase frequency?

Average the delivered order count across active buyers.

purchases = 1.03341973906896034619

[Query](../sql/business_queries/15.sql) · [Result](../reports/olist/sql/15.csv)

## 16   What is the average time between purchases?

Within each buyer subtract the previous purchase date. Same-day gaps are valid.

mean_days = 79.1474358974358974

[Query](../sql/business_queries/16.sql) · [Result](../reports/olist/sql/16.csv)

## 17   How many customers are new each month?

Group each buyer’s earliest delivered purchase by its month.

month = 2016-09 · new_buyers = 1

[Query](../sql/business_queries/17.sql) · [Result](../reports/olist/sql/17.csv)

## 18   What is the monthly cohort retention rate?

Divide active buyers by first-month buyers in the same cohort. Missing later periods require care.

cohort = 2016-09 · month = 2016-09 · buyers = 1 · retention = 1.00000000000000000000

[Query](../sql/business_queries/18.sql) · [Result](../reports/olist/sql/18.csv)

## 19   Which customers belong to high-value segments?

Use the documented high-value and champion rules. These labels depend on recency.

buyer_code = 4a2cd709fb8d · segment = High value · monetary = 13440.00

[Query](../sql/business_queries/19.sql) · [Result](../reports/olist/sql/19.csv)

## 20   Which customers have become inactive under a defined rule?

Measure days since last purchase relative to the snapshot. Inactivity is not permanent churn.

buyer_code = 4b8ae60e4bd0 · recency = 714

[Query](../sql/business_queries/20.sql) · [Result](../reports/olist/sql/20.csv)

## 21   Which products generate the most merchandise value?

Sum delivered item prices by product ID.

product = bb50f2e236e5eea0100680137654686c · gmv = 63560.00

[Query](../sql/business_queries/21.sql) · [Result](../reports/olist/sql/21.csv)

## 22   Which product categories sell the most units?

Count item lines within each translated category.

category = bed_bath_table · units = 10953

[Query](../sql/business_queries/22.sql) · [Result](../reports/olist/sql/22.csv)

## 23   Which categories have the highest average price?

Average single-unit prices. This gives more weight to frequently sold products.

category = computers · unit_price = 1098.9152763819095477

[Query](../sql/business_queries/23.sql) · [Result](../reports/olist/sql/23.csv)

## 24   Which categories receive the lowest review scores?

Count each rated order once per linked category and review sample sizes.

category = security_and_services · score = 2.5 · rated = 2

[Query](../sql/business_queries/24.sql) · [Result](../reports/olist/sql/24.csv)

## 25   Which products contribute most to total sales?

Divide each product total by total delivered item value with a window sum.

product = bb50f2e236e5eea0100680137654686c · share_pct = 0.48073220955140309739

[Query](../sql/business_queries/25.sql) · [Result](../reports/olist/sql/25.csv)

## 26   What percentage of sales comes from the top 20% of products?

Sort products by value and use the first of five equal-count groups.

top_fifth_pct = 74.8247702922373295

[Query](../sql/business_queries/26.sql) · [Result](../reports/olist/sql/26.csv)

## 27   Which categories show increasing demand?

Compare item counts across adjacent eligible months. The query requires sales in both.

category = auto · month = 2018-07 · n = 341 · prior = 295

[Query](../sql/business_queries/27.sql) · [Result](../reports/olist/sql/27.csv)

## 28   Which products are frequently purchased together?

Deduplicate products within each order before pairing. Check support before using lift.

p = 36f60d45225e60c7da4558b070ce4b60 · q = e53e557d5a159f5aa2c5e995dfdf244b · k = 34 · support = 0.00035241194883807707 · confidence = 0.30909090909090909091 · lift = 193.6394332939787485

[Query](../sql/business_queries/28.sql) · [Result](../reports/olist/sql/28.csv)

## 29   What is the median product price?

Use percentile_cont for the median of the full item-price distribution.

median = 74.9

[Query](../sql/business_queries/29.sql) · [Result](../reports/olist/sql/29.csv)

## 30   Which products have the highest freight-to-price ratio?

Divide total product freight by total item price with a zero guard.

product = 8a3254bee785a526d548a81a9bc3c9be · ratio = 23.0431372549019608

[Query](../sql/business_queries/30.sql) · [Result](../reports/olist/sql/30.csv)

## 31   Which states generate the most sales?

Group order-level merchandise by customer state.

state = SP · sales = 5067633.16

[Query](../sql/business_queries/31.sql) · [Result](../reports/olist/sql/31.csv)

## 32   Which cities have the most customers?

Count distinct buyers within state and city to distinguish names shared across states.

state = SP · city = Sao Paulo · buyers = 14528

[Query](../sql/business_queries/32.sql) · [Result](../reports/olist/sql/32.csv)

## 33   Which regions have the highest average order value?

Average order value within each state. Inspect sample size as well.

state = PB · aov = 217.7694777562862669

[Query](../sql/business_queries/33.sql) · [Result](../reports/olist/sql/33.csv)

## 34   Which regions experience the longest delivery times?

Compute mean delivery time from valid timestamps by state.

state = RR · mean_days = 29.3875460140018

[Query](../sql/business_queries/34.sql) · [Result](../reports/olist/sql/34.csv)

## 35   Which states have the highest freight charges?

Check both total and average freight to separate scale from intensity.

state = SP · total = 702069.99 · per_order = 17.3346334658403496

[Query](../sql/business_queries/35.sql) · [Result](../reports/olist/sql/35.csv)

## 36   What is the average delivery duration?

Use the elapsed duration from purchase to recorded arrival, excluding invalid intervals.

days = 12.558217098051948 · eligible = 96470

[Query](../sql/business_queries/36.sql) · [Result](../reports/olist/sql/36.csv)

## 37   What percentage of orders arrive late?

Only eligible delivered orders with valid date comparisons enter the denominator.

late_pct = 6.77309007981755986300 · eligible = 96470

[Query](../sql/business_queries/37.sql) · [Result](../reports/olist/sql/37.csv)

## 38   Which sellers deliver the most orders?

Count distinct delivered orders linked to a seller.

seller = 6560211a19b47992c3666cc44a7e94c0 · orders = 1819

[Query](../sql/business_queries/38.sql) · [Result](../reports/olist/sql/38.csv)

## 39   Which sellers receive the best reviews?

Average rated order scores once per seller and order, requiring ten ratings.

seller = 48efc9d94a9834137efd9ea76b065a38 · mean_rating = 5.0 · rated = 33

[Query](../sql/business_queries/39.sql) · [Result](../reports/olist/sql/39.csv)

## 40   Which sellers have high cancellation rates?

Count cancellations among orders linked to each seller. Orders without item lines cannot be attributed.

seller = 81783131d2a97c8d44d406a4be81b5d9 · linked = 13 · canceled_pct = 38.46153846153846153800

[Query](../sql/business_queries/40.sql) · [Result](../reports/olist/sql/40.csv)

## 41   What is the relationship between delays and review scores?

Group order-level scores by late indicator. This measures association only.

late = 0 · mean_rating = 4.290589164793965 · rated = 89443

[Query](../sql/business_queries/41.sql) · [Result](../reports/olist/sql/41.csv)

## 42   Which sellers have the longest processing times?

Use purchase-to-dispatch time for associated orders with a minimum of ten valid observations.

seller = ecccfa2bb93b34a3bf033cc5d1dcdc69 · avg_days = 22.680988618827158 · eligible = 12

[Query](../sql/business_queries/42.sql) · [Result](../reports/olist/sql/42.csv)

## 43   What is the typical dispatch-to-delivery duration?

Use median carrier-to-customer time to reduce the effect of extreme delays.

median_transit_days = 7.100312499999999

[Query](../sql/business_queries/43.sql) · [Result](../reports/olist/sql/43.csv)

## 44   Which payment method is most common?

Count payment records for each method. One order may contribute multiple records.

method = credit_card · payments = 76795

[Query](../sql/business_queries/44.sql) · [Result](../reports/olist/sql/44.csv)

## 45   What is the average payment value by payment method?

Average payment amounts within a method. A payment can be just part of an order.

method = credit_card · mean_payment = 163.3190206393645420

[Query](../sql/business_queries/45.sql) · [Result](../reports/olist/sql/45.csv)

## 46   How do installment counts relate to order value?

Collapse payments to maximum installments per order before averaging basket value.

installments = 0 · mean_basket = 64.6400000000000000 · orders = 2

[Query](../sql/business_queries/46.sql) · [Result](../reports/olist/sql/46.csv)

## 47   What is the average customer review score?

Average valid review records rather than filling missing reviews with zero.

mean_rating = 4.0864206240425703

[Query](../sql/business_queries/47.sql) · [Result](../reports/olist/sql/47.csv)

## 48   What percentage of reviews are negative?

Count reviews scoring one or two over all valid review records.

negative_pct = 14.68898653551560106400

[Query](../sql/business_queries/48.sql) · [Result](../reports/olist/sql/48.csv)

## 49   Which categories show declining satisfaction?

Compare adjacent eligible months with ten rated orders per category in each.

category = home_appliances_2 · month = 2018-07 · score = 4.136363636363637 · prior = 4.722222222222222 · n = 22

[Query](../sql/business_queries/49.sql) · [Result](../reports/olist/sql/49.csv)

## 50   How do customer ratings change over time?

Group individual reviews by linked purchase month. Creation-month trends answer a different question.

month = 2016-09 · mean_rating = 1.00000000000000000000 · reviews = 4

[Query](../sql/business_queries/50.sql) · [Result](../reports/olist/sql/50.csv)