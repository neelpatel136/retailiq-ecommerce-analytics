# Olist decision notes

Delivered order value excludes freight. The snapshot spans September 2016 to October 2018, with sparse edges. Unless a period is named, use the entire snapshot. SQL evidence is in reports/olist/sql. These are associations. Test proposed changes before assigning financial impact.

| Evidence | Observation | Decision and limitation |
|---|---|---|
| comparison.sql · Overview | June to July 2018 sales rose R$11,875.60. Volume contributed R$8,421.82 and average basket R$3,453.78. | Check daily volume. July has an extra trading day. |
| Q06 · Sales | November 2017 reached R$987,765.37, the strongest eligible month. | Compare campaign calendars before assuming this peak repeats. |
| Q11–13 · Customers | 2,801 of 93,358 buyers ordered again, about 3.00%. | Test a follow-up message against a control. Later buyers had less time to return. |
| Q22 · Products | Bed, bath and table led with 10,953 delivered units. | Review availability with sellers. Demand alone cannot establish profit. |
| Q26 · Products | The top fifth of products contributed 74.82% of delivered sales. | Monitor availability and seller concentration for these goods. Price differences matter. |
| Q28 · Basket pairs | The most common distinct pair occurred in just 34 orders. | Require support before proposing bundles. High lift alone can reflect rare products. |
| Q31 · Geography | São Paulo state generated R$5,067,633.16. | Compare per-buyer spend by region before reallocating promotions. Population differs. |
| Q36–37 · Delivery | 6.77% of 96,470 eligible orders arrived late. Mean delivery took 12.56 days. | Review route-level delay distributions. Eight delivered orders lack valid timing. |
| Q41 · Delivery | Rated on-time orders averaged 4.29 stars versus 2.27 for late orders. | Pilot proactive updates within similar routes. Survey participation and seller mix can confound the difference. |
| Q44 · Payments | Credit cards account for 76,795 payment records. | Check checkout reliability. A record can be one part of a split payment. |
| Q47–48 · Reviews | 14.69% of reviews scored one or two. | Read a Portuguese sample before assigning causes. Blank text is inconclusive. |
| models/olist/delay.csv · Predictions | Logistic recall was 87.7% but precision only 5.0%. | Avoid automatic interventions. Recalibrate on recent labels and evaluate cost per true warning. |
