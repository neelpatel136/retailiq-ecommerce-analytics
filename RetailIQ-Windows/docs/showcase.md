# Portfolio and viva preparation

## Two-minute explanation

RetailIQ investigates a question a sales manager could ask at a monthly meeting. When sales increase, are customers ordering more often or spending more per basket? I used nine files from the Olist Brazilian marketplace. They record orders, items, payments and reviews at different levels of detail.

The first challenge was avoiding double counting. Imagine two products and two payment records. Joining both tables directly creates four rows. I aggregated each source independently, checked totals and loaded the results into PostgreSQL. The SQL and Python totals agree on 96,478 delivered orders and R$13.22 million of merchandise.

From June to July 2018, delivered merchandise increased by R$11,875.60. The order count increased by 60. At June’s basket value these additional orders explain roughly 71 percent of the change. But July had one more day. When I divide by the number of days, orders actually fell from 203 to 199 per day.

I would review comparable trading periods before increasing targets. I would also investigate delivery reliability. Late orders had lower ratings, but the delay model produced too many false warnings for automatic customer messages. The next step is a controlled test of service updates.

## Five-minute live demo

- 0:00–0:40   State the question, dataset, currency and date limitations.
- 0:40–1:40   Select June and July 2018. Read both effects and divide orders by days.
- 1:40–2:25   Filter SP, compare top categories, export the table and open the SQL panel.
- 2:25–3:10   Open Customers. Explain the unique buyer ID and why new cohorts lack full history.
- 3:10–4:05   Open Delivery and Predictions. Discuss the rating gap and false alarms.
- 4:05–5:00   Show SQL query 41, the fan-out test and a proposed controlled service experiment.

## Gujrlish

Aa project ma ek order mate be items ane be payments hoy to direct join thi chaar rows bane. Etle pehla darek table ma order pramane total kariye. Pachhi join kariye. June karta July ma 60 vadhare orders hata, pan July ma ek divas pan vadhu hato. Divas pramane joiye to orders ochha thaya. Aa reason thi monthly sales sathe daily orders pan check karva joie.

## GitHub description

RetailIQ explores Olist sales, buyer cohorts and delivery quality through Python, PostgreSQL, Streamlit, Excel and 50 reproducible SQL questions.

## LinkedIn draft

Why did sales rise while daily orders fell? I explored June and July 2018 in the Olist marketplace data. July recorded 60 extra delivered orders, but the month also had an extra day. Daily orders fell about 2.3%. My RetailIQ project shows the calculations, a test for duplicate sales and the precision limits of a delivery model. Data credit belongs to Olist under CC BY-NC-SA 4.0.

## Resume drafts

Use only after personally reproducing and reviewing the work. Disclose assistance according to the applicable rules.

- Analysed 99,441 Olist orders using Python and 50 PostgreSQL queries, reconciling delivered item value across two database loads.
- Developed a sales comparison that separates order count and basket effects in an interactive Streamlit dashboard.
- Compared three weekly forecasting methods on 12 held-out weeks and evaluated delivery alerts using precision and recall.
