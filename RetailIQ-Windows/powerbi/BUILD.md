# Power BI Desktop · Olist

1. Open a blank report. In Transform data → Manage parameters create a Text parameter named ExportFolder with the absolute path to the exports folder. Avoid a final slash.
2. For each .pq file create a blank query named after its file stem. Paste the file into Advanced Editor. Close and apply. Use decimal currency for BRL and percentage for rates. Create a calculated table with `Calendar = CALENDAR(MIN(Orders[day]),MAX(Orders[day]))`. Mark Date as date key.
3. Use single direction one-to-many relationships. Calendar[Date] → Orders[day], Customers[buyer] → Orders[buyer], Orders[order_id] → each of Items, Payments and Reviews on order_id. Customers covers delivered buyers. Retain blank buyers on the all-status view. Leave Monthly, Weeks, Delay, Elbow and Clusters disconnected as validation or model snapshots. Avoid auto-relationships. Calendar filters affect the order facts only.
4. Add each line of measures.dax separately as a measure. Import theme.json via View. Use a 16:9 page, title and source at top, slicers on left, cards above visuals and detail matrix below. See docs/brief.md for chart inventory.
5. Create these pages. Use purchase date and state as synchronized slicers except on the model page. Keep item, payment and review filters local to their facts.
   - Overview — cards for Delivered, Buyers, Merchandise BRL, Basket, Monthly growth, Score. Line by Calendar month and ranked Items[category].
   - Sales — compare monthly and annual growth with line charts. Restrict comparisons to Feb 2017–Jul 2018 and use full periods.
   - Customers — segment by Customers[segment], group first_day by month, chart Repeat rate. Import data/processed/olist/cohorts.csv separately for the matrix.
   - Products — rank product and category by Merchandise BRL and Items sold. Basket represents selected item spend for participating orders.
   - Geography — map state with Brazil as country, matrix of buyers and freight by city.
   - Delivery — show Late rate, Delivery days and transit. Rank seller by Baskets with item. For seller ratings import query 39 separately as an aggregate.
   - Payments and reviews — display Paid BRL by method, installment breakdown, score distribution and complaint keywords.
   - Forecast — Weeks day on X, actual and exponential on Y. Add Weekly MAE and Delay table. Label this as a frozen backtest.
   - Actions — use reports/insights.md. Add buttons to supporting pages.
6. Add a drill-through from product to item details, a tooltip showing order count, a clear-filter bookmark and a dynamic Selected month title. For refresh time use a blank query with `= DateTimeZone.FixedUtcNow()` converted to table.
7. Refresh, compare June and July 2018 with sql/comparison.sql, verify filters, then save as RetailIQ.pbix. Desktop verification is pending. Regenerate exports via python -m src.powerbi.
