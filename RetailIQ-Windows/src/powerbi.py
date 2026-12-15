from pathlib import Path
import pandas as pd
import json

out = Path("powerbi")
(out / "exports").mkdir(exist_ok=True)


def save(name, x):
    x.to_csv(out / "exports" / (name + ".csv"), index=False, float_format="%.8f")
    cols = []
    for k in x:
        typ = {
            "M": "type datetime",
            "i": "Int64.Type",
            "f": "type number",
            "b": "type logical",
        }.get(x[k].dtype.kind, "type text")
        if k == "day":
            typ = "type date"
        cols.append('{"' + k + '", ' + typ + "}")
    (out / (name + ".pq")).write_text(
        'let\n  Source = Csv.Document(File.Contents(ExportFolder & "/'
        + name
        + '.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),\n  Headers = Table.PromoteHeaders(Source),\n  Typed = Table.TransformColumnTypes(Headers,{'
        + ",".join(cols)
        + '},"en-US")\nin Typed'
    )


for k in ["orders", "items", "payments", "reviews", "customers", "monthly"]:
    x = pd.read_parquet("data/processed/olist/" + k + ".parquet")
    if k == "orders":
        x["day"] = x.day.dt.strftime("%Y-%m-%d")
    save(k.title(), x)
for k in ["weeks", "delay", "clusters", "elbow"]:
    save(k.title(), pd.read_csv("models/olist/" + k + ".csv"))
(out / "theme.json").write_text(
    json.dumps(
        {
            "name": "RetailIQ",
            "dataColors": ["#2563EB", "#0D8387", "#D97706", "#0F172A", "#DC2626"],
            "background": "#F8FAFC",
            "foreground": "#0F172A",
            "tableAccent": "#2563EB",
        }
    )
)
