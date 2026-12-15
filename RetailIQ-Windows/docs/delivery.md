# Delivery inventory
The tested path uses Python, Parquet, Streamlit and a local PostgreSQL server. The browser explorer is also standalone. No accounts were connected or deployments performed.
| # | Requested item | Location | Status | Evidence or next step |
|---|---|---|---|---|
| 1 | Complete working source code | app and src | Completed | Python 3.12, see tests.txt |
| 2 | Downloadable project ZIP | RetailIQ.zip | Completed | Extract and rerun tests |
| 3 | Dataset acquisition instructions | README.md | Completed | Nine CSV headers checked |
| 4 | Synthetic demo dataset | data/sample | Completed | 3,200 demo orders |
| 5 | Data cleaning scripts | src/pipeline.py | Completed | Header, key and duration checks |
| 6 | Automated ETL pipeline | src/pipeline.py | Partial | Two runs compared. Full reload only |
| 7 | PostgreSQL database scripts | sql/warehouse.sql and src/db.py | Completed | PostgreSQL 16.2, postgres.txt |
| 8 | ER diagram | docs/diagrams/Relationships.svg | Completed | Graphviz export |
| 9 | Star schema diagram | docs/diagrams/Star_schema.svg | Completed | Logical view model |
| 10 | At least 50 SQL business queries | sql/business_queries | Completed | 50 outputs per dataset |
| 11 | Ten organized Jupyter Notebooks | notebooks | Completed | 10 executed analysis bodies and notebook format checks |
| 12 | Excel analysis workbook | excel/RetailIQ.xlsx | Partial | 12 sheets and cached formula checks. Static pivot summary, no native slicer |
| 13 | Power BI dashboard or supported construction package | powerbi/BUILD.md | External verification | Build in Desktop following BUILD.md. No PBIX |
| 14 | At least 25 DAX measures | powerbi/measures.dax | External verification | 32 expressions supplied. Check in Desktop |
| 15 | Functional Streamlit application | app/main.py | Completed | 13 routes via AppTest |
| 16 | Customer segmentation analysis | data/processed/olist/customers.parquet | Completed | 93,358 distinct buyers |
| 17 | Sales forecasting model | models/olist/forecast.json | Completed | 12 held-out weeks |
| 18 | Delivery delay prediction model | models/olist/logistic.joblib | Completed | Chronological split. Low precision |
| 19 | Model evaluation report | models/olist/delay.csv | Completed | See forecast.json for errors |
| 20 | Data quality report | data/processed/olist/quality.csv | Completed | 9 file checksums and row counts |
| 21 | Business insights report | reports/insights.md | Completed | 12 observations with evidence |
| 22 | Automated report generation | src/report.py | Partial | Daily, weekly, monthly CSV and PDF generated. Scheduler unverified |
| 23 | Architecture diagrams | docs/diagrams | Completed | 9 editable diagrams and exports |
| 24 | AWS integration configuration | cloud/README.md | External verification | Cloud account and cost approval required |
| 25 | Terraform configuration | cloud/terraform | External verification | HCL parsed. Run validation with provider before use |
| 26 | Docker configuration | docker-compose.yml | External verification | Docker runtime required |
| 27 | GitHub Actions workflows | .github/workflows/test.yml | External verification | Run in GitHub Actions. Local tests executed separately |
| 28 | Automated testing suite | tests/test_retail.py | Completed | Pytest local run |
| 29 | Actual test execution report | reports/tests.txt | Completed | See postgres.txt for live database run |
| 30 | Complete README.md | README.md | Completed | Local instructions and limits |
| 31 | Beginner-friendly installation guide | Setup.bat and Start.bat | External verification | Requires Windows and Python launcher |
| 32 | Troubleshooting guide | README.md | Completed | Local and database issues |
| 33 | Academic project report | reports/RetailIQ-Report.docx and PDF | Completed | 13 PDF pages. Student fields remain editable |
| 34 | Project presentation | reports/RetailIQ-Slides.pptx and PDF | Completed | 15 slides rendered |
| 35 | Interview preparation document | docs/interview.md | Completed | 95 Q&A prompts |
| 36 | Resume bullet points | docs/showcase.md | Completed | 3 drafts. Personalize after reproducing |
| 37 | LinkedIn project description | docs/showcase.md | Completed | Draft only |
| 38 | Project demonstration script | docs/showcase.md | Completed | Two-minute and five-minute versions |
| 39 | Dashboard screenshots | dashboards/screenshots | Completed | Firefox local run |
| 40 | Project completion checklist | docs/delivery.md | Completed | 40 inventory entries |

## Scope notes
The supplied brief is in docs/brief.md. The code uses a small module layout. The database uses views for dimensions. Raw and staging data stay in files and memory. No incremental upsert, automatic retry or live email service is included. The local workflow rebuilds the snapshot and uses the run log for inspection. Report exports are fixed snapshots. Static dashboard labels and reports use the supplied Olist period.
The app uses contextual filters. The state map is optional and needs online tiles. Seller and category associations are descriptive. Review topics use simple Portuguese keyword matches. Predictive CLV is deferred due to limited repeat activity. Optional AI, anomaly, usage monitoring and hosted infrastructure extensions were not deployed.