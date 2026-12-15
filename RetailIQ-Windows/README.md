RetailIQ | E-commerce sales and customer analysis
RetailIQ uses Brazilian e-commerce orders from Olist to explore sales, repeat purchases, delivery times and customer reviews.

July 2018 sales rose 1.39% over June, but sales per day fell 1.88%. July had one more day. The dashboard lets you compare the two months across Brazil or narrow the results to one state.

Try the offline dashboard
1. Extract the entire ZIP and open RetailIQ-Quickview.html in a modern browser.
2. Select Olist Brazil, compare June 2018 with July 2018, and choose Brazil for the national total.
3. Check the sales figures against the table below. Then select a state, change the metric or export a CSV.
The HTML file contains a fixed summary. The Demo option uses fictional transactions. For delivery details, product breakdowns, customer cohorts, forecasting and data quality checks, use the 13-page Streamlit app. It reads the included Parquet files. Both dashboards work without PostgreSQL or AWS.
Why did monthly sales rise?
Measure	June 2018	July 2018
Calendar days	30	31
Merchandise sales	R$856,077.86	R$867,953.46
Sales per calendar day	R$28,535.93	R$27,998.50
Monthly sales increased by R$11,875.60. Holding the average order value at June’s level, the extra orders accounted for R$8,421.82. Applying the increase in average order value to July’s orders accounted for the remaining R$3,453.78.

July had more orders in total and fewer orders per day. For a daily sales target, compare the daily averages or use periods of equal length.

Across the full snapshot, 96,478 of 99,441 orders were delivered. The merchandise on those delivered orders totalled R$13,221,498.11. This measure excludes freight and does not represent Olist’s revenue or profit.
Run Streamlit on Windows 10 or 11
1. Extract the ZIP into a new folder where you can save files. Keep any earlier copy separate.
2. Open RetailIQ-Windows and double-click Start.bat. Leave the terminal open.
3. The launcher checks for 64-bit Python 3.12, 3.13 or 3.11. It can find a standard local installation even if the py launcher is missing.
4. If it finds no compatible version, press Y to let the bundled Windows x64 tool uv download Python 3.12 into .retailiq-python and create .venv. Press N for manual instructions. The initial download and package installation require internet access.
5. Open the dashboard if it doesn’t open automatically. Press Ctrl+C in the terminal to stop it.
Use Start.bat to reopen the app and Setup.bat to reinstall dependencies. Keep .venv and .retailiq-python in their original locations.

Gujrlish — ZIP ne nava folder ma extract karo. RetailIQ-Windows folder kholo ane Start.bat par double-click karo. Jo Python na male, to download karva mate Y dabavo. Setup vakhate internet chalu rakhjo. App vaparta hoy tya sudhi terminal bandh na karta. Internet vagar dashboard jova mate RetailIQ-Quickview.html kholo.
Manual setup in PowerShell
Install 64-bit Python 3.12 from python.org. Open PowerShell in the folder containing this README.
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app\main.py --server.address localhost
In VS Code, run Python: Select Interpreter and select .venv\Scripts\python.exe. For the remaining commands, activate the environment with .\.venv\Scripts\Activate.ps1. If PowerShell blocks activation, replace python in each command with .\.venv\Scripts\python.exe.
Linux and macOS
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app/main.py
Rebuild the data and reports
Run these commands from the project root using the virtual environment’s Python.
Demo data
The included synthetic CSVs are ready to import. Generating a new demo dataset requires the headers from all nine Olist files.
python -m src.pipeline --mode demo
python -m src.models demo
python -m src.report --mode demo
python -m pytest -q
Olist data
Back up the supplied snapshot before replacing it. Download the Brazilian E-Commerce Public Dataset by Olist and extract all nine CSVs directly into data/raw/. Match the filenames in data/sample/ and keep those sample files as schema references. The project includes derived tables and omits raw review messages.
python -m src.pipeline --mode olist
python -m src.models olist
python -m src.report --mode olist --asof 2018-07-31
python -m src.powerbi
python -m src.excel
Each run reloads the full dataset. The pipeline checks columns and identifiers, sets invalid rows aside and aggregates the accepted records. Inspect run.json, quality.csv, dictionary.csv and the rejected rows in data/processed/olist/. Compare checksums to identify changes.

The models and tests target the supplied historical release. The Excel workbook assumes 18 eligible months. After a refresh, regenerate or update the standalone HTML, reports, notebook outputs, interview answers and slides as needed. They do not update automatically.
Schedule a weekly refresh on Windows
In Task Scheduler, choose Create Basic Task and set a weekly trigger. Adjust the example paths to match your project folder.
Field	Value
Program	powershell.exe
Arguments	"-File ""C:\RetailIQ\scripts\refresh.ps1"" -Mode demo"
Start in	C:\RetailIQ
The optional -Database flag replaces reporting tables in the configured database. Scheduled GitHub runs refresh only the demo reports and send no email.
Optional PostgreSQL lab
Use a dedicated database. The loader replaces six warehouse tables in one transaction. Loading the demo replaces the Olist data in those same tables.
- Local installation — Install PostgreSQL 16 and pgAdmin. Create a database named retailiq owned by your local account. The usual port is 5432.
- Docker Desktop — Copy .env.example to .env. Replace both password placeholders with the same long, random alphanumeric password. Run docker compose --profile database up -d db. Use host port 5433.
Set DATABASE_URL in .env to match your user, password, host, port and database. Keep .env out of Git.
python -m src.db olist
The loader creates the schemas and runs 50 queries. See reports/olist/sql/ for up to 25 sample rows per query.
1. Run sql/comparison.sql in pgAdmin. The expected sales difference is 11875.60.
2. Run sql/business_queries/41.sql to inspect the ratings gap.
3. Run the loader again and compare totals. To switch to fictional data, run python -m src.db demo.
For read-only access, grant an existing analyst role USAGE on the warehouse and analytics schemas and SELECT on their tables and views. Keep the loader login private. Use EXPLAIN ANALYZE on a SELECT query to see whether date or buyer filters use the indexes in sql/warehouse.sql.
Back up and restore
Back up before replacing data. For a restore, first create an empty database named retailiq_restore. Replace retail with your username and add -p 5433 to both commands if using Docker.
pg_dump -Fc -h localhost -U retail -d retailiq -f retailiq.dump
pg_restore -h localhost -U retail -d retailiq_restore retailiq.dump
Verify row counts in the restored database before switching connections.
Explore the reports
Tool	Where to start
Excel	Open excel/RetailIQ.xlsx and change the two blue month selectors on Executive Dashboard. KPI Calculations compares state totals with overall sales.
Power BI	Follow [the build guide](powerbi/BUILD.md). Use Power BI Desktop to create and verify the PBIX file.
Jupyter	Run python -m pip install jupyterlab, then python -m jupyter lab. Open notebooks/ and run the cells in order.
The Excel cross-tab is precomputed. To build a PivotTable, import powerbi/exports/Orders.csv through Data → From Text/CSV. Load it as a table and choose Insert → PivotTable. Filter status to delivered, put month in Rows and state in Columns, and sum gmv in Values. Add a state slicer if useful.
Run with Docker or publish a portfolio
Run docker compose up --build dashboard and visit localhost:8501. Stop the container with docker compose down. The dashboard uses snapshots. Run imports and the optional database loader on the host.

For GitHub Pages, check account eligibility and review LICENSE. In a separate repository, copy the quick view as index.html and include the licence. Select the publishing branch and root folder in Pages settings.

For the full project, install Git and create an empty GitHub repository. Review git status and the staged files before pushing. Exclude secrets, private data and completed academic forms. See [the AWS lab](cloud/README.md) for cloud deployment.

Before exposing the app, restrict network access, enable HTTPS and authentication, and disable raw exports for sensitive sources. Store secrets outside the code, grant read-only access where appropriate, review dependencies and audit logs, test a restore and check budget controls.
Troubleshooting
Problem	What to check
Python missing	Open a new terminal. If the Windows launcher is installed, run py -0p to list versions. Otherwise, try Start.bat.
Missing module	Use the same virtual environment for package installation and Streamlit.
Port busy	Add --server.port 8502 to the Streamlit command and open localhost:8502.
Missing CSV	Check the working directory and look for an extra folder inside data/raw/.
Database connection refused	Check the service, host, credentials and port. Streamlit can run independently.
No matching rows	Widen the purchase date range or reset filters. A blank score means the score is unknown.
Workbook locked	Close Excel before rebuilding the workbook.
Blank Power BI visuals	Check the relationships and source path in [the build guide](powerbi/BUILD.md).
Project files
- [Methods and definitions](docs/methods.md), [SQL query index](docs/queries.md) and [nine diagrams](docs/diagrams/)
- [Business recommendations](reports/insights.md) and [delivery checklist](docs/delivery.md)
- [Interview questions](docs/interview.md) and [viva preparation](docs/showcase.md)
- [Test output](reports/tests.txt) and [PostgreSQL results](reports/postgres.txt)
The academic files and slides are in reports/. Complete the name and disclosure fields before submission.
Data source and licence
The cleaned and aggregated data comes from the Olist Brazilian E-Commerce Public Dataset by Olist. Review CC BY-NC-SA 4.0 and LICENSE before sharing the data.