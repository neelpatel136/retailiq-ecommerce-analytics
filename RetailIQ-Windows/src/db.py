"""Load the curated snapshot atomically into a dedicated PostgreSQL database."""

import os, sys, io
from pathlib import Path
import pandas as pd
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def load(mode):
    path = Path("data/processed") / mode
    with psycopg2.connect(os.environ["DATABASE_URL"]) as conn, conn.cursor() as cur:
        cur.execute(Path("sql/warehouse.sql").read_text())
        names = ["orders", "customers", "items", "payments", "reviews", "monthly"]
        cur.execute("TRUNCATE " + ",".join(names))
        for name in names:
            x = pd.read_parquet(path / (name + ".parquet"))
            for col in set(x) & {"late", "units"} if name == "orders" else []:
                x[col] = x[col].astype("Int64")
            b = io.StringIO()
            x.to_csv(
                b,
                index=False,
                header=False,
                columns=list(x.columns),
                date_format="%Y-%m-%d %H:%M:%S",
            )
            b.seek(0)
            cur.execute("select * from " + name + " limit 0")
            cols = [d.name for d in cur.description]
            assert cols == list(x), (cols, list(x))
            cur.copy_expert("COPY " + name + " FROM STDIN CSV", b)
        cur.execute(
            "INSERT INTO audit.refreshes(dataset,orders,gmv) SELECT %s,count(*),sum(gmv) FROM d RETURNING *",
            (mode,),
        )
        print(cur.fetchone())
        cur.execute("ANALYZE warehouse.orders")


def queries(mode):
    out = Path("reports") / mode / "sql"
    out.mkdir(parents=True, exist_ok=True)
    with psycopg2.connect(os.environ["DATABASE_URL"]) as conn, conn.cursor() as cur:
        cur.execute("SET search_path=warehouse,analytics,public")
        cur.execute("select dataset from audit.refreshes order by at_utc desc limit 1")
        assert cur.fetchone()[0] == mode
        for file in sorted(Path("sql/business_queries").glob("*.sql")):
            cur.execute(file.read_text())
            t = pd.DataFrame(
                cur.fetchmany(25), columns=[d.name for d in cur.description]
            )
            t.to_csv(out / (file.stem + ".csv"), index=False)
        print("Executed", len(list(out.glob("*.csv"))), "queries")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "demo"
    if mode not in ["demo", "olist"]:
        raise ValueError(mode)
    load(mode)
    queries(mode)
