# RetailIQ — E-Commerce Sales & Customer Intelligence Platform

Build, test and document RetailIQ as a local application for analysing orders from the Olist marketplace. Give a sales manager a way to investigate changes in sales, a marketing analyst a way to measure repeat purchases and an operations manager a way to identify delivery problems.

Start with one question. **When sales change, is the change driven by the number of orders or the amount customers spend per order?** Let the user select two complete months and compare delivered merchandise value, order count and average order value. Show how to reproduce the result in SQL. Use this first working example to verify the pipeline before building the remaining views.

Prepare the code and supporting materials for a student who will demonstrate the project on GitHub, LinkedIn, in interviews and at a college viva. Explain the reasoning behind the analysis so the student can defend it.

## How to deliver the project

Build the files in the workspace. Start with the specification and continue through implementation, testing and packaging. Use the 40-item checklist at the end to track progress.

1. **Local application.** Use Python, PostgreSQL and Streamlit. Make a fresh installation usable with the supplied demo data, without paid services. Keep the original Olist import available as a separate mode.
2. **Analysis and reporting.** Complete the SQL, notebooks, Excel, Power BI, customer analysis, forecasts, tests and scheduled reports. Reconcile results across tools for the same dates and filters.
3. **Portfolio and submission.** Package the code, evidence, academic report, slides, interview materials and Windows instructions. Identify anything that requires a separate application to verify.
4. **Optional extensions.** Prepare the AWS configuration and deployment guide. Leave live deployment off unless authorized. Add advanced features only after the core workflow passes its tests.

If a dependency is missing, continue with the independent tasks. Mark the affected output clearly. A successful demo run only verifies the demo workflow. Report the real-data run separately.

## Decisions the analysis should support

- Where did sales rise or fall? Compare categories, products, cities and states. Check changes in order volume, prices and seasonal demand.
- Which buyers returned? Measure repeat purchases and retention by first-purchase month. Identify segments worth investigating.
- Where did deliveries arrive late? Compare regions and examine how delays relate to review scores and recurring complaints.
- Which decisions can the evidence support? Quantify uncertainty, identify gaps in the source data and suggest a follow-up test for each proposed action.
- Which reports can the team refresh automatically? Use shared definitions for each KPI and make the reporting date visible.

## Source data and demo mode

Olist Brazilian E-Commerce Public Dataset

[https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

**Use the following source files**

1. olist_customers_dataset.csv
2. olist_orders_dataset.csv
3. olist_order_items_dataset.csv
4. olist_order_payments_dataset.csv
5. olist_order_reviews_dataset.csv
6. olist_products_dataset.csv
7. olist_sellers_dataset.csv
8. olist_geolocation_dataset.csv
9. product_category_name_translation.csv

**Before starting development**

- Verify the actual source schema.
- Inspect every CSV file.
- Calculate actual row and column counts.
- Identify primary and foreign keys.
- Identify relationships among tables.
- Verify date ranges.
- Identify missing values.
- Identify duplicate records.
- Check source licensing and attribution requirements.
- Create a complete data dictionary.

### Source handling

- Preserve the original raw dataset.
- Never silently modify original source files.
- Store cleaned and transformed data separately.
- Calculate dataset statistics from actual files.
- Do not invent dataset sizes or analysis findings.
- Keep the original currency as Brazilian Real, BRL.
- Preserve valid Portuguese characters and source text.
- Translate product categories using the supplied translation file.
- Use customer_unique_id for repeat customer analysis.
- Treat customer_id as the order-linked customer identifier.
- Document geographic and historical limitations.

The Olist dataset may not contain actual product purchase costs, marketing expenses, inventory balances, refunds, advertising spending or customer acquisition costs.

Do not fabricate these as observed business facts.

Where necessary, create a clearly separated optional synthetic business scenario for calculations that require missing data.

Label all synthetic data, assumptions and estimated values.

**If the original dataset cannot be downloaded automatically**

- Provide exact manual download instructions.
- Create a configurable raw-data folder.
- Provide a dataset validation script.
- Provide a small synthetic sample for testing.
- Allow the project to run in demo mode.
- Clearly identify demo mode throughout the application.

## Tools and local setup

Use the tools below for the tasks indicated. Keep alternatives optional.

### A. Programming

- Python 3
- SQL

### B. Data processing

Pandas, NumPy, SQLAlchemy, PyArrow, Requests where required.

### C. Database

- PostgreSQL
- pgAdmin or DBeaver
- SQLite or DuckDB as an optional lightweight alternative

### D. Spreadsheet analysis

Microsoft Excel, Power Query, Pivot Tables, Pivot Charts, Advanced Excel formulas.

### E. Data visualization

Microsoft Power BI, DAX, Matplotlib, Seaborn, Plotly.

### F. Interactive web application

- Streamlit
- Plotly
- Custom CSS where useful

### G. Machine learning and statistics

- Scikit-learn
- SciPy
- Statsmodels

### H. Cloud computing

AWS S3, AWS IAM, AWS Athena, AWS Glue Data Catalog where required, Amazon CloudWatch where useful.

### I. Automation and DevOps

Git, GitHub, GitHub Actions, Docker, Docker Compose, Python logging, Task Scheduler or Cron.

### J. Development tools

Visual Studio Code, Jupyter Notebook, PostgreSQL client, Power BI Desktop.

Prefer free and open-source tools for the local implementation.

Provide a fully functional local version that does not require paid cloud resources, credit cards or paid API subscriptions.

Keep AWS integration as an optional deployment extension.

## Architecture diagrams

Show how the source files pass through validation, staging and the warehouse. Trace how queries and models feed dashboards, reports and decisions. Supply labelled Mermaid diagrams and exportable versions.

1. High-level system architecture
2. Data flow diagram
3. ETL pipeline diagram
4. Database ER diagram
5. Star schema diagram
6. Machine learning workflow
7. Dashboard navigation diagram
8. Optional AWS cloud architecture
9. CI/CD workflow

Explain the purpose of every architectural component.

## Data cleaning

Create a reproducible Python data-cleaning pipeline.

**Requirements**

- Data type correction
- Missing value analysis
- Duplicate detection
- Invalid date detection
- Date and time conversion
- Currency and numeric validation
- Invalid price detection
- Invalid freight value detection
- Order status standardization
- Product category translation
- Text normalization
- Geographic data standardization
- Customer identifier validation
- Referential integrity checks
- Outlier detection
- Data consistency checks
- Data quality reporting

Handle missing values according to business meaning.

**Cleaning decisions**

- A missing delivery date for a cancelled order may be valid.
- A missing review comment does not mean a negative review.
- A missing product category should be identified explicitly.
- High-value transactions should not automatically be deleted.
- Multiple payment methods for one order may be valid.
- Multiple geolocation records for one postal prefix require\
  appropriate aggregation before joining.

**Create a cleaning report containing**

- Original row counts
- Cleaned row counts
- Missing value percentages
- Duplicate counts
- Invalid record counts
- Quarantined records
- Transformations performed
- Reasons for exclusions
- Before-and-after comparisons

Never remove records without documenting the reason.

## Database and warehouse

Design a PostgreSQL database.

Create five schemas named `raw`, `staging`, `warehouse`, `analytics` and `audit`.

Create normalized source tables and a dimensional model optimized for reporting.

### Dimension tables

dim_customer, dim_product, dim_seller, dim_date, dim_geography, dim_payment_type, dim_product_category.

### Fact tables

fact_orders, fact_order_items, fact_payments, fact_reviews, fact_delivery, fact_customer_activity.

### Analytical tables or views

daily_sales_summary, monthly_sales_summary, product_performance, customer_lifetime_summary, customer_rfm_segments, customer_retention, geographic_performance, seller_performance, delivery_performance, payment_analysis, review_analysis, sales_forecast.

**Requirements**

Primary keys, Foreign keys, Unique constraints, Appropriate indexes, Check constraints, Views, Materialized views where useful, Transactions, Reusable SQL functions where appropriate, Data dictionary, Query optimization, Backup and restore procedures.

### Prevent double-counting

Clearly define what one row represents in every table.

Prevent double-counting caused by directly joining order items, payments and reviews at different levels of detail.

Aggregate each table to the required level before combining it with other transactional tables.

Validate order counts and monetary totals after joins.

For example, an order with two items and two payment records produces four rows in a direct join. If the items cost R$60 and R$40 and the payments are R$70 and R$30, both totals must stay at R$100. Use this as a regression test with zero freight. Adding another review must leave both totals unchanged.

## ETL pipeline

Build an automated ETL pipeline.

### Extract

- Read the original CSV files.
- Validate filenames and required columns.
- Record source-file checksums.
- Detect newly added or modified files.

### Transform

- Clean and standardize data.
- Validate relationships.
- Create calculated fields.
- Build analytical tables.
- Generate customer segments.
- Calculate business KPIs.

### Load

- Load validated data into PostgreSQL.
- Support full refresh.
- Support incremental loading where technically appropriate.
- Prevent duplicate records.
- Maintain audit information.
- Refresh analytical views.

**Coverage**

- Pipeline execution logs
- Error handling
- Retry mechanisms
- Failed-record quarantine
- Execution timestamps
- Row-count reconciliation
- Pipeline duration
- Data freshness indicators
- Idempotent execution

Running the same pipeline twice with unchanged input must not duplicate transactions or change business totals.

**Provide a command such as**

`python -m src.pipeline`

Provide separate commands for validation, transformation, database loading, forecasting and report generation.

## Exploratory notebooks

Create organized Jupyter Notebooks.

### Notebook 01 — Dataset understanding

Source description, Dataset structure, Data types, Table relationships, Summary statistics.

### Notebook 02 — Data quality and cleaning

Missing values, Duplicate records, Data quality issues, Outlier investigation, Cleaning decisions.

### Notebook 03 — Sales analysis

Daily sales, Weekly sales, Monthly sales, Annual sales, Merchandise value trends, Average order value, Order volume, Growth rates, Seasonal patterns.

### Notebook 04 — Customer analysis

Unique customers, First-time customers, Repeat customers, Customer retention, Purchase frequency, Customer spending, Customer cohorts.

### Notebook 05 — Product analysis

Top-selling products, Product category performance, Product share of merchandise value, Low-performing products, Product price distribution, Product demand trends.

### Notebook 06 — Geographic analysis

State-wise performance, City-wise performance, Customer distribution, Seller distribution, Delivery performance by region, Freight cost by region.

### Notebook 07 — Delivery and operations

Delivery duration, Late delivery rate, On-time delivery rate, Order processing time, Seller processing performance, Delivery delays and review scores.

### Notebook 08 — Customer reviews

Review score distribution, Positive and negative reviews, Customer complaint patterns, Review trends, Product category satisfaction, Portuguese-language review analysis.

### Notebook 09 — Customer segmentation

RFM analysis, Customer clustering, Repeat purchase behaviour, Customer value analysis.

### Notebook 10 — Predictive analytics

Feature engineering, Baseline models, Model training, Model evaluation, Sales forecasting, Prediction limitations.

**Each notebook must contain**

Business question, Approach, Executable code, Visualizations, Observations, Business interpretation, Limitations, Recommendations supported by evidence.

## 50 SQL business questions

Create at least 50 executable SQL business queries, progressing from basic to advanced concepts.

Organize queries into separate SQL files.

**Include the following SQL topics**

- SELECT
- WHERE
- DISTINCT
- ORDER BY
- GROUP BY
- HAVING
- CASE WHEN
- INNER JOIN
- LEFT JOIN
- FULL OUTER JOIN where relevant
- Subqueries
- Common Table Expressions
- Recursive CTEs where appropriate
- Aggregate functions
- Date functions
- String functions
- COALESCE
- NULLIF
- ROW_NUMBER
- RANK
- DENSE_RANK
- LAG
- LEAD
- NTILE
- Running totals
- Moving averages
- Percentile calculations
- Cohort analysis
- Query execution plans
- Index optimization

The queries must answer real business questions.

### Sales analysis

1. What is total delivered merchandise value?
2. How many orders were placed?
3. What is the average delivered order value?
4. What is monthly sales growth?
5. What is year-over-year growth for comparable periods?
6. Which month generated the highest sales?
7. What is the seven-day moving average of sales?
8. Which day of the week generates the most orders?
9. What percentage of orders are cancelled?
10. What is cumulative merchandise value over time?

### Customer analysis

11. How many unique customers purchased?
12. How many customers purchased more than once?
13. What is the repeat purchase rate?
14. Who are the highest-spending customers using anonymous IDs?
15. What is average purchase frequency?
16. What is the average time between purchases?
17. How many customers are new each month?
18. What is the monthly cohort retention rate?
19. Which customers belong to high-value segments?
20. Which customers have become inactive under a defined rule?

### Product analysis

21. Which products generate the most merchandise value?
22. Which product categories sell the most units?
23. Which categories have the highest average price?
24. Which categories receive the lowest review scores?
25. Which products contribute most to total sales?
26. What percentage of sales comes from the top 20% of products?
27. Which categories show increasing demand?
28. Which products are frequently purchased together?
29. What is the median product price?
30. Which products have the highest freight-to-price ratio?

### Geographic analysis

31. Which states generate the most sales?
32. Which cities have the most customers?
33. Which regions have the highest average order value?
34. Which regions experience the longest delivery times?
35. Which states have the highest freight charges?

### Delivery and seller analysis

36. What is the average delivery duration?
37. What percentage of orders arrive late?
38. Which sellers deliver the most orders?
39. Which sellers receive the best reviews?
40. Which sellers have high cancellation rates?
41. What is the relationship between delays and review scores?
42. Which sellers have the longest processing times?
43. What is the typical dispatch-to-delivery duration?

### Payment and review analysis

44. Which payment method is most common?
45. What is the average payment value by payment method?
46. How do installment counts relate to order value?
47. What is the average customer review score?
48. What percentage of reviews are negative?
49. Which categories show declining satisfaction?
50. How do customer ratings change over time?

**For each SQL query include**

Business question, SQL code, Explanation, Expected output columns, Actual result when the dataset is available, Business interpretation, Relevant data limitations.

## KPI definitions

Create a formal KPI dictionary.

**Coverage**

- Total orders
- Delivered orders
- Cancelled orders
- Unique customers
- New customers
- Repeat customers
- Merchandise value
- Payment value
- Freight value
- Average order value
- Average selling price
- Month-over-month growth
- Year-over-year growth
- Customer retention rate
- Repeat purchase rate
- Purchase frequency
- Historical customer value
- Customer lifetime value estimate
- Average delivery time
- On-time delivery rate
- Late delivery rate
- Cancellation rate
- Average review score
- Negative review rate
- Seller performance
- Product category contribution
- Forecast accuracy

Use consistent definitions across SQL, Excel, Python, Power BI and Streamlit.

**Example formulas**

Delivered merchandise value = SUM(item price for delivered orders)

Average Order Value = Delivered merchandise value / Distinct delivered orders

Repeat Purchase Rate = Customers with at least two delivered orders / Customers with at least one delivered order × 100

Monthly Growth = (Current month value - Previous month value) / Previous month value × 100

On-Time Delivery Rate = Orders delivered on or before estimated delivery date / Delivered orders with valid comparison dates × 100

Cancellation Rate = Cancelled orders / Total placed orders × 100

Define the inclusion criteria, date field and denominator for every KPI.

Return a clearly identified unavailable value when a denominator is zero or required data is missing.

Distinguish marketplace merchandise value from company revenue.

Do not claim actual net profit, advertising ROI or acquisition cost without supporting source data.

Use the purchase month for the opening comparison. State when a chart switches to a delivery or review date. For the same selection, delivered order count multiplied by unrounded average order value must equal delivered merchandise value.

An order can contain several sellers or categories. Use item prices for their merchandise totals. Count distinct orders within each group and warn that these counts may overlap. Where only order-level reviews, delivery dates or cancellations are available, report associations and the number of eligible orders. Explain any restriction to single-seller orders. Mark a question unanswerable if the data cannot support attribution.

## Customer analysis

### RFM analysis

**Calculate**

- Recency
- Frequency
- Monetary value

**Create documented customer segments such as**

- Champions
- Loyal customers
- High-value customers
- Potential loyalists
- New customers
- At-risk customers
- Inactive customers

Use a reproducible reference date based on the dataset.

Handle customers with identical purchase frequencies and avoid forcing invalid quantile groups.

### Cohort analysis

**Requirements**

- First-purchase month
- Cohort size
- Repeat activity by month
- Monthly retention
- Cohort retention heatmap

Do not treat unobserved future months as zero retention.

### Customer lifetime value

Calculate observed historical customer spending.

Provide predictive CLV only when the available transaction history supports a defensible model.

Explain the assumptions, observation period and uncertainty.

### Customer segmentation

Implement K-Means clustering as an optional comparison with rule-based RFM segmentation.

**Coverage**

- Feature selection
- Scaling
- Outlier handling
- Elbow method
- Silhouette score
- Cluster interpretation
- Segment distribution

### Market basket analysis

Identify frequently purchased product combinations.

Calculate support, confidence and lift where sufficient multi-product transactions exist.

### Customer inactivity

Define an inactivity threshold based on transaction behaviour.

Do not describe inactivity as confirmed permanent churn.

## Forecasting and model evaluation

Implement practical machine learning features that provide measurable business value.

### Model 1 — Sales forecasting

Predict future weekly or monthly merchandise value.

**Compare appropriate models such as**

- Naive baseline
- Seasonal naive baseline where history supports it
- Moving average
- Exponential smoothing
- Linear regression with time features
- Random Forest with lag features
- ARIMA or SARIMA where suitable

**Evaluate using**

MAE, RMSE, WAPE, MAPE when actual values permit.

Use chronological training and testing splits.

Avoid data leakage.

Exclude incomplete reporting periods where necessary.

Display historical sales, predicted sales and suitable prediction intervals.

Do not claim that a complex model is better unless it outperforms a simple baseline on unseen data.

### Model 2 — Customer segmentation

Use RFM features and clustering to identify meaningful customer groups.

### Model 3 — Delivery delay prediction

Predict whether an order is likely to arrive late using only information available at the defined prediction time.

**Possible models**

- Logistic Regression
- Decision Tree
- Random Forest

**Evaluate using**

Precision, Recall, F1-score, Confusion matrix, ROC-AUC where appropriate, Class imbalance analysis.

### Model 4 — Customer review analysis

Analyse review scores and available review text.

Use Portuguese-compatible text processing.

If a reliable sentiment model is unavailable, use clearly defined review-score categories and descriptive text analysis.

Do not present review-score-derived labels as independently validated sentiment predictions.

Save trained models, evaluation reports and feature definitions.

## Excel workbook

Create a Excel workbook.

**Required sheets**

1. Project Overview
2. Data Dictionary
3. Data Quality
4. Cleaned Data Sample
5. Sales Analysis
6. Customer Analysis
7. Product Analysis
8. Geographic Analysis
9. Delivery Analysis
10. Pivot Tables
11. KPI Calculations
12. Executive Dashboard

**Use appropriate Excel features**

Excel Tables, XLOOKUP, INDEX and MATCH, SUMIFS, COUNTIFS, AVERAGEIFS, IFERROR, Conditional formatting, Data validation, Pivot Tables, Pivot Charts, Slicers, Power Query where supported, Interactive charts.

Keep calculations formula-driven where appropriate.

Include an Excel refresh guide.

If native Excel features cannot be generated in the current environment, provide a valid workbook with supported features and exact instructions for completing the remaining features.

Do not label ordinary tables as functional Pivot Tables.

## Power BI report

Create a Power BI reporting solution.

**Use**

- Star schema
- Date dimension
- Validated relationships
- Power Query transformations
- DAX measures
- Drill-through
- Cross-filtering
- Interactive slicers
- Dynamic titles
- Report tooltips
- Bookmarks where useful
- Conditional formatting
- Reset filters
- Data refresh timestamp

Create the following dashboard pages.

### Page 1 — Executive overview

**KPI cards**

Total merchandise value, Total orders, Unique customers, Average order value, Monthly growth, Average review score.

**Charts**

Monthly sales trend, Sales by category, Geographic distribution, Order status distribution, Top-performing products, New versus returning customers.

### Page 2 — Sales performance

Daily and monthly sales, Quarterly comparison, Year-over-year comparison, Moving averages, Seasonal analysis, Average order value trend, Sales contribution by category.

### Page 3 — Customer intelligence

New customers, Returning customers, Customer retention, Purchase frequency, RFM segmentation, Cohort heatmap, Historical customer value, Customer geographic distribution.

### Page 4 — Product performance

Top products, Bottom-performing products, Product category rankings, Product price distribution, Product demand trends, Category review scores, Product contribution analysis.

### Page 5 — Geographic intelligence

Brazil state-level map, City-level performance, Regional merchandise value, Regional customer distribution, Freight charges, Delivery duration, Regional satisfaction.

### Page 6 — Delivery and seller performance

Average delivery time, Late delivery rate, On-time delivery rate, Seller rankings, Seller processing duration, Estimated versus actual delivery, Delivery delay distribution.

### Page 7 — Payment and customer reviews

Payment method distribution, Payment value trends, Installment analysis, Review score distribution, Negative review rate, Common complaint themes.

### Page 8 — Sales forecast

Historical versus predicted sales, Forecast horizon, Model comparison, Forecast error, Prediction intervals, Model limitations.

### Page 9 — Business recommendations

Key findings, Areas requiring investigation, Recommended actions, Supporting metrics, Expected business benefits, Risks and limitations.

### Filters

**Include appropriate filters for**

Date range, Year, Month, State, City, Product category, Seller, Payment method, Order status, Customer segment.

Create at least 25 useful DAX measures.

Store DAX expressions in a documented text file.

If a genuine PBIX file can be created and validated, include it in the deliverables.

**If Power BI Desktop is unavailable, provide**

- Power BI-ready data exports
- Complete DAX measures
- Power Query M scripts
- Relationship definitions
- Report theme JSON
- Page-by-page visual construction instructions
- Dashboard layout specifications
- A supported PBIP project where feasible

Never create a fake or renamed PBIX file.

## Streamlit application

Develop a fully functional Streamlit web application.

This application should provide a live portfolio demonstration for recruiters who do not have Power BI installed.

The application must use actual database queries or validated analytical exports.

### Navigation

Overview, Sales Analytics, Customer Intelligence, Product Analytics, Geographic Analytics, Delivery Analytics, Seller Performance, Payment Analytics, Customer Reviews, Predictive Analytics, Data Quality, Business Insights, About Project.

### Functional requirements

- Interactive filters
- Date-range selection
- Dynamic KPI cards
- Searchable tables
- Sortable columns
- Pagination
- Interactive Plotly charts
- Drill-down analysis
- CSV export
- Excel export
- Report generation
- Reset filters
- Last refresh timestamp
- Loading indicators
- Empty states
- Helpful error messages
- Responsive layout
- Caching for repeated queries
- Demo mode using synthetic data
- Clear dataset source information

All filters must update relevant metrics and charts.

Every displayed button must work.

Do not include placeholder buttons, invented statistics or charts with disconnected sample values.

## Dashboard design

Design for a manager comparing periods and investigating exceptions. Place the date range, active filters and last refresh above the charts. Show the unit, comparison period and sample size beside each metric where useful. Use text or symbols alongside colour to signal a change.

### Colour palette

- Primary navy: #0F172A
- Primary blue: #2563EB
- Secondary cyan: #0891B2
- Success green: #059669
- Warning amber: #D97706
- Error red: #DC2626
- Background: #F8FAFC
- Card background: #FFFFFF
- Primary text: #0F172A
- Secondary text: #64748B
- Border: #E2E8F0

**Typography**

- Inter
- Roboto
- System sans-serif fallback

Include a dark theme where practical.

**Use**

- Sidebar with the active page highlighted
- Clear page headings
- Compact KPI cards
- Consistent chart colours
- Readable axis labels
- Currency formatting
- Percentage formatting
- Meaningful chart tooltips
- Accessible icons

**Avoid**

- Excessive gradients
- Decorative animations
- Unnecessary illustrations
- Overcrowded charts
- Misleading chart scales
- Unnecessary 3D charts
- Random colours
- Excessive rounded cards

Choose chart types based on the business question.

## Optional AWS deployment

Implement an optional AWS architecture.

**Use**

- Amazon S3 for raw and processed files
- AWS IAM for access management
- AWS Glue Data Catalog for metadata where appropriate
- Amazon Athena for SQL analysis
- Amazon CloudWatch for monitoring
- AWS Lambda for lightweight automation where justified
- Amazon SNS for optional notifications

**Create separate storage locations for**

Raw data, Cleaned data, Processed data, Analytical exports, Machine learning models, Reports, Logs.

**Requirements**

Private storage, Encryption, Least-privilege permissions, Secure credential management, Cost-conscious resource selection, Query-efficient Parquet exports, Data partitioning, Resource tagging, Logging, Backup considerations, Resource cleanup instructions.

Provide Terraform configuration where practical.

**Coverage**

variables.tf, main.tf, outputs.tf, providers.tf, terraform.tfvars.example.

**Document**

AWS account setup, Configuration, Deployment, Expected cost drivers, Budget alerts, Testing, Resource removal.

Do not provision paid cloud services without explicit approval.

Do not describe any cloud resource as guaranteed free.

The complete core project must also run locally without AWS.

## Scheduled reports

**Automate the following workflows**

Dataset validation, Data cleaning, Database loading, Data quality checks, Analytical table refresh, KPI calculation, Sales forecasting, Report generation, Logging.

**Generate**

Daily sales report, Weekly performance report, Monthly executive summary, Data quality report, Forecast evaluation report.

**Support configurable scheduling using**

- Windows Task Scheduler
- Cron
- GitHub Actions where suitable

For historical datasets, allow reports to run with a configured reporting date instead of using today's date automatically.

Include optional email notification configuration.

Use environment variables for credentials.

Keep external notifications disabled by default.

## Security and privacy

Implement appropriate data security practices.

- Environment variables
- .env.example
- Secure database connections
- Parameterized SQL queries
- Read-only database access for dashboards
- Input validation
- Anonymous customer identifiers
- Restricted export of sensitive information
- Secure credential handling
- Appropriate file permissions
- Dependency management
- Project backups
- Safe error messages

**Do not commit**

Passwords, API keys, AWS credentials, Private database connection strings, Personal customer information, Local environment files, Terraform state files.

Provide a production security checklist.

## Tests and evidence

Use Pytest and SQL-based data quality tests.

**Create automated tests for**

1. Required files
2. Required columns
3. Data types
4. Missing values
5. Primary key uniqueness
6. Foreign key integrity
7. Duplicate transactions
8. Invalid prices
9. Invalid dates
10. Missing customer identifiers
11. Incorrect order status
12. Delivered merchandise value calculation
13. Average order value
14. Customer retention
15. Repeat purchase rate
16. Delivery performance
17. Customer segmentation
18. ETL pipeline execution
19. Incremental data loading
20. Duplicate pipeline execution
21. Database connection
22. Dashboard filters
23. Data exports
24. Forecast evaluation
25. Error handling

**Create specific test cases for**

One order containing multiple products, One order containing multiple payments, One order containing multiple reviews, A customer placing multiple orders, Cancelled orders, Missing delivery dates, Missing customer reviews, Zero-value denominators, Empty filtered datasets, Duplicate input files.

**Reconcile important results across**

Raw CSV files, PostgreSQL, Python, Excel, Power BI, Streamlit.

Run all tests that the environment supports.

**Create a test report containing**

Test name, Expected result, Actual result, Pass or fail status, Evidence, Fix applied, Remaining limitations.

Do not report any test as passed unless it has actually run.

## Repository structure

Use this repository layout.

```text
retailiq/
├── app/
│   ├── main.py
│   ├── pages/
│   ├── components/
│   ├── services/
│   └── styles/
├── data/
│   ├── raw/
│   ├── staging/
│   ├── processed/
│   ├── warehouse/
│   ├── sample/
│   └── rejected/
├── notebooks/
├── src/
│   ├── ingestion/
│   ├── cleaning/
│   ├── transformation/
│   ├── database/
│   ├── analytics/
│   ├── forecasting/
│   ├── segmentation/
│   ├── reporting/
│   ├── validation/
│   ├── utils/
│   └── pipeline.py
├── sql/
│   ├── schemas/
│   ├── tables/
│   ├── views/
│   ├── business_queries/
│   ├── quality_checks/
│   └── optimization/
├── powerbi/
│   ├── dax/
│   ├── power_query/
│   ├── themes/
│   └── documentation/
├── excel/
├── models/
├── reports/
├── dashboards/
│   └── screenshots/
├── cloud/
│   ├── terraform/
│   └── documentation/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── data_quality/
├── docs/
│   ├── architecture/
│   ├── diagrams/
│   ├── data_dictionary/
│   └── setup/
├── scripts/
├── .github/
│   └── workflows/
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pyproject.toml
├── README.md
└── LICENSE
```

Keep generated files and large source datasets out of Git where required by licensing or repository size restrictions.

## Project documentation

Use README.md as the starting point. Link to detailed guides so each procedure has one maintained version. Cover the following topics.

1. Project title
2. Project overview
3. Business problem
4. Project objectives
5. Dataset source
6. Technology stack
7. Architecture diagram
8. Database schema
9. Data cleaning methodology
10. ETL pipeline explanation
11. SQL analysis
12. KPI definitions
13. Dashboard screenshots
14. Machine learning methodology
15. Actual business findings
16. Recommendations
17. Installation guide
18. How to run locally
19. AWS deployment guide
20. Testing instructions
21. Project structure
22. Known limitations
23. Future improvements
24. References
25. Licensing and attribution

**Also create**

- Data dictionary
- KPI dictionary
- Technical documentation
- Business requirements document
- ETL documentation
- Database documentation
- Dashboard user guide
- Troubleshooting guide
- Testing report
- Deployment guide
- Project walkthrough
- Interview preparation guide

Use clear and natural technical English.

Explain important engineering decisions and trade-offs.

Avoid generic promotional language, unnecessary buzzwords, repetitive introductions and unsupported achievements.

## Findings and recommendations

Generate at least 10 meaningful findings from the actual dataset when enough evidence is available.

**For each finding include**

Business question, Supporting metric, Relevant time period, SQL query or notebook reference, Visualization, Observed pattern, Possible explanation, Recommended action, Potential impact, Limitations.

**Investigate questions such as**

- Which categories contribute most to merchandise value?
- Which customer groups purchase repeatedly?
- Which locations experience delivery problems?
- Are delivery delays associated with lower review scores?
- Which sellers require operational investigation?
- Which products have high freight charges?
- How does purchasing behaviour change by season?
- Which categories have declining customer satisfaction?
- How predictable is future demand?
- Which customer segments deserve further investigation?

Quantify recommendations when defensible.

Do not invent revenue improvements or cost savings.

Distinguish correlation from causation.

Clearly separate observed results from proposed experiments and hypothetical business improvements.

## Optional advanced features

After completing and testing all core features, implement appropriate advanced extensions.

- AI-assisted business insight summaries
- Natural-language analytics interface
- Automated anomaly detection
- Customer review topic classification
- Geographic delivery distance estimation
- Market basket analysis
- What-if profitability simulation
- Automated PDF executive reports
- Dashboard usage monitoring
- Data freshness notifications
- Data warehouse optimization
- Incremental data processing
- Data lineage visualization

AI-generated summaries must be grounded in calculated metrics.

Do not expose database credentials or raw customer data to external AI services.

If implementing natural-language database queries, use a restricted read-only interface with validated query templates, result limits and appropriate access controls.

The core application must function without an AI subscription.

## Academic report

Create a academic project report based on the implemented project and actual evidence.

**Include the following chapters**

1. Title Page
2. Student and Guide Details as Editable Placeholders
3. Declaration Template
4. Acknowledgement
5. Abstract
6. Table of Contents
7. List of Figures
8. List of Tables
9. Introduction
10. Problem Definition
11. Project Objectives
12. Scope
13. Literature Review
14. Existing System
15. Proposed System
16. Feasibility Study
17. Software Requirements
18. Hardware Requirements
19. System Architecture
20. Data Flow Diagrams
21. ER Diagram
22. Database Design
23. Data Collection
24. Data Cleaning
25. ETL Implementation
26. Exploratory Data Analysis
27. SQL Implementation
28. Dashboard Implementation
29. Machine Learning Implementation
30. Cloud Integration
31. Testing
32. Actual Results
33. Business Insights
34. Limitations
35. Future Enhancements
36. Conclusion
37. References
38. Appendices

Include genuine screenshots of the implemented project.

Use consistent formatting, numbered headings, captions, page numbers and tables.

Generate editable DOCX and PDF versions where supported.

Do not invent academic references, signatures, approvals, certifications or implementation results.

## Presentation and interview preparation

Create a 15-slide presentation.

- Slide 1 — Project introduction
- Slide 2 — Business problem
- Slide 3 — Project objectives
- Slide 4 — Dataset overview
- Slide 5 — Technology stack
- Slide 6 — System architecture
- Slide 7 — Database design
- Slide 8 — Data cleaning and ETL
- Slide 9 — SQL analytics
- Slide 10 — Dashboard demonstration
- Slide 11 — Customer segmentation
- Slide 12 — Predictive analytics
- Slide 13 — Business insights
- Slide 14 — Limitations and future improvements
- Slide 15 — Conclusion

**Also provide**

- 30 Data Analyst interview questions and answers
- 20 SQL interview questions based on this project
- 15 Python interview questions
- 10 Power BI interview questions
- 10 Machine Learning interview questions
- 10 project viva questions
- A two-minute project explanation
- A five-minute project demonstration script
- A LinkedIn project description
- Three resume bullet points
- A GitHub repository description

Base all resume claims on demonstrated work and measured results.

Explain the project in simple English and Roman-script Gujrlish for learning and viva preparation.

## Windows setup and deployment guide

Provide beginner-friendly setup instructions for Windows using Visual Studio Code.

**Explain**

1. How to install Python
2. How to install PostgreSQL
3. How to install VS Code
4. How to install Git
5. How to download the dataset
6. Where to place CSV files
7. How to create a virtual environment
8. How to install dependencies
9. How to configure environment variables
10. How to create the database
11. How to run the ETL pipeline
12. How to execute SQL queries
13. How to run Jupyter Notebooks
14. How to launch Streamlit
15. How to connect Power BI
16. How to run automated tests
17. How to generate reports
18. How to upload the project to GitHub
19. How to deploy the portfolio demonstration
20. How to troubleshoot common errors

Provide exact PowerShell commands.

**Explain**

Which folder to open, Which terminal to use, Which command to run, What output to expect, How to verify success, How to resolve common errors.

Provide both Docker and non-Docker setup options.

Create a local setup script and an application start script.

For public portfolio hosting, provide a lightweight deployment option using anonymized, permitted analytical exports.

Verify current hosting requirements before claiming that any deployment option is free.

## Code and attribution

Follow software engineering and data analytics practices.

- Write maintainable, modular code.
- Use meaningful filenames and variable names.
- Follow Python PEP 8 conventions.
- Use type hints where useful.
- Write SQL in a consistent style.
- Keep configuration separate from code.
- Write comments that explain important decisions.
- Avoid unnecessary abstractions.
- Remove unused dependencies.
- Remove dead code.
- Use reusable functions.
- Provide meaningful error messages.
- Document external sources.
- Respect open-source licences.
- Write original project-specific implementations.
- Do not copy complete projects from GitHub.
- Do not fabricate development history.
- Do not fabricate performance metrics.
- Do not fabricate screenshots.
- Do not generate fake test results.
- Do not make unsupported originality or AI-detection claims.

The project should be understandable enough for a student to independently explain and modify during an interview.

## Delivery checklist

Track these items by number. Record the file path, status and test evidence for each one. For a blocked item, specify the dependency and the next verification step.

1. Complete working source code
2. Downloadable project ZIP
3. Dataset acquisition instructions
4. Synthetic demo dataset
5. Data cleaning scripts
6. Automated ETL pipeline
7. PostgreSQL database scripts
8. ER diagram
9. Star schema diagram
10. At least 50 SQL business queries
11. Ten organized Jupyter Notebooks
12. Excel analysis workbook
13. Power BI dashboard or supported construction package
14. At least 25 DAX measures
15. Functional Streamlit application
16. Customer segmentation analysis
17. Sales forecasting model
18. Delivery delay prediction model
19. Model evaluation report
20. Data quality report
21. Business insights report
22. Automated report generation
23. Architecture diagrams
24. AWS integration configuration
25. Terraform configuration
26. Docker configuration
27. GitHub Actions workflows
28. Automated testing suite
29. Actual test execution report
30. Complete README.md
31. Beginner-friendly installation guide
32. Troubleshooting guide
33. Academic project report
34. Project presentation
35. Interview preparation document
36. Resume bullet points
37. LinkedIn project description
38. Project demonstration script
39. Dashboard screenshots
40. Project completion checklist

## Acceptance criteria

Check each condition first in demo mode and then with Olist data where available.

- The application starts successfully.
- Demo mode works independently.
- The original dataset can be imported.
- Data cleaning is reproducible.
- Database tables are created correctly.
- Repeated ETL execution does not duplicate data.
- SQL queries execute correctly.
- Dashboard metrics reconcile with source records.
- Dashboard filters work.
- Export buttons work.
- Each eligible customer appears in one RFM segment. Segment counts reconcile to the eligible customer total.
- Forecasting includes baseline comparisons.
- Test results are documented.
- No credentials are exposed.
- Setup instructions are verified.
- The application handles missing and empty data.
- The project is reproducible from a clean environment.
- Documentation reflects the actual implementation.

**Use one status per deliverable**

- Completed and tested
- Completed but requires external verification
- Partially completed
- Blocked by missing dependency
- Optional future enhancement

Before delivery, extract the ZIP into a clean folder, check its internal paths and follow the documented startup steps. Run the available tests, fix failures and check that no credentials are included. Record the commands and results.

Return the downloadable files, the completed status table and a short guide in simple English and Roman-script Gujrlish. Start the guide with the exact steps for opening the dashboard and reproducing the two-month comparison.