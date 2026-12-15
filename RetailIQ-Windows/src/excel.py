import pandas as pd
from pathlib import Path

p = Path("data/processed/olist")
o = pd.read_parquet(p / "orders.parquet")
d = o[o.status == "delivered"]
i = pd.read_parquet(p / "items.parquet")
i = i[i.order_id.isin(d.order_id)]
c = pd.read_parquet(p / "customers.parquet")
m = pd.read_parquet(p / "monthly.parquet").query("complete").reset_index(drop=True)
tables = {
    "Data Dictionary": pd.read_csv(p / "dictionary.csv"),
    "Data Quality": pd.read_csv(p / "quality.csv"),
    "Cleaned Data Sample": d[
        ["day", "state", "city", "gmv", "freight", "days", "rating"]
    ].tail(500),
    "Sales Analysis": m[["month", "gmv", "orders", "aov", "late", "rating"]],
    "Customer Analysis": c.groupby("segment")
    .agg(
        buyers=("buyer", "size"),
        gmv=("monetary", "sum"),
        mean_orders=("frequency", "mean"),
    )
    .reset_index(),
    "Product Analysis": i.groupby("category")
    .agg(units=("price", "size"), gmv=("price", "sum"))
    .sort_values("gmv", ascending=False)
    .reset_index(),
    "Geographic Analysis": d.groupby("state")
    .agg(orders=("order_id", "size"), gmv=("gmv", "sum"), days=("days", "mean"))
    .sort_values("gmv", ascending=False)
    .reset_index(),
    "Delivery Analysis": d.groupby("late")
    .agg(orders=("order_id", "size"), days=("days", "mean"), rating=("rating", "mean"))
    .reset_index(),
    "Pivot Tables": d[d.month.isin(m.month)]
    .pivot_table(
        index="month", columns="state", values="gmv", aggfunc="sum", fill_value=0
    )
    .reset_index(),
}
with pd.ExcelWriter(
    "excel/RetailIQ.xlsx", engine="xlsxwriter", datetime_format="yyyy-mm-dd"
) as w:
    b = w.book
    intro = b.add_worksheet("Project Overview")

    def fmt(color, size=11, bg="#FFFFFF", **opts):
        return b.add_format(
            dict(
                font_name="Calibri",
                font_color=color,
                font_size=size,
                bg_color=bg,
                valign="vcenter",
                **opts,
            )
        )

    title = fmt("#FFFFFF", 18, "#102947", bold=True)
    label = fmt("#FFFFFF", 11, "#117D86", bold=True)
    amt = fmt("#123052", 13, "#ECF3FF", num_format="#,##0.00", bold=True)
    text = fmt("#27425F", 12, text_wrap=True)

    def base(s, name, n):
        s.hide_gridlines(2)
        s.set_column(0, n, 19)
        s.set_row(0, 38)
        s.merge_range(0, 0, 0, n, "   RetailIQ    /    " + name, title)
        s.set_landscape()
        s.fit_to_pages(1, 1)

    base(intro, "Olist Brazil", 5)
    for j, line in enumerate(
        [
            "01    Open Executive Dashboard. Choose two purchase months in the blue cells.",
            "02    Sales cover delivered merchandise only, in BRL. Freight and payment amounts are separate.",
            "03    Sales Analysis and Pivot Tables cover February 2017 to July 2018. Other summaries use the full snapshot.",
            "04    Cleaned Data Sample contains only 500 rows. The workbook summaries use the complete processed data.",
            "05    Pivot Tables is a precomputed state cross-tab. To explore it, use Insert > PivotTable on a table or import the full Orders CSV.",
            "06    Refresh with python -m src.excel after running the Olist pipeline. See docs for audit steps.",
            "Source   Olist Brazilian E-Commerce Public Dataset  /  Adapted under CC BY-NC-SA 4.0.",
        ]
    ):
        intro.set_row(2 + j, 42)
        intro.merge_range(2 + j, 0, 2 + j, 5, line, text)
    for j, (name, x) in enumerate(tables.items()):
        x.to_excel(w, sheet_name=name, index=False, header=False, startrow=3)
        s = w.sheets[name]
        base(s, name, max(4, len(x.columns) - 1))
        s.freeze_panes(3, 1)
        s.add_table(
            2,
            0,
            2 + len(x),
            len(x.columns) - 1,
            {
                "name": "Data" + str(j),
                "style": "Table Style Medium 2",
                "columns": [{"header": a} for a in x],
            },
        )
        for k, col in enumerate(x.columns):
            s.set_column(
                k,
                k,
                (
                    min(
                        50,
                        max(17, len(col) + 4, x[col].astype(str).str.len().max() + 2),
                    )
                    if x[col].dtype == "object"
                    else 18
                ),
                b.add_format(
                    {
                        "num_format": (
                            "0.0%"
                            if col == "late" and name == "Sales Analysis"
                            else "#,##0.00" if x[col].dtype.kind == "f" else "General"
                        )
                    }
                ),
            )
        if "gmv" in x:
            k = list(x).index("gmv")
            s.conditional_format(
                3, k, 2 + len(x), k, {"type": "data_bar", "bar_color": "#A3E3D9"}
            )
    s = b.add_worksheet("KPI Calculations")
    base(s, "Check the month totals", 5)
    s.write_row(
        2, 0, ["Month", "Sales", "Orders", "Basket", "State total", "Difference"], label
    )
    for k, x in m.iterrows():
        r = k + 4
        s.write("A" + str(r), x.month)
        for col, formula, val in [
            (
                "B",
                f"SUMIFS('Sales Analysis'!B4:B21,'Sales Analysis'!A4:A21,A{r})",
                x.gmv,
            ),
            (
                "C",
                f"INDEX('Sales Analysis'!C4:C21,MATCH(A{r},'Sales Analysis'!A4:A21,0))",
                x.orders,
            ),
            ("D", f'IFERROR(B{r}/C{r},"")', x.aov),
            ("E", f"SUM('Pivot Tables'!B{r}:AB{r})", x.gmv),
            ("F", f"ROUND(B{r}-E{r},2)", 0),
        ]:
            s.write_formula(col + str(r), "=" + formula, amt, val)
    b.define_name("Periods", "='KPI Calculations'!$A$4:$A$21")
    s = b.add_worksheet("Executive Dashboard")
    base(s, "What changed sales?", 7)
    s.activate()
    s.set_tab_color("#2563EB")
    s.write_row(
        2, 0, ["Period", "Month", "BRL sales", "Orders", "Average basket"], label
    )
    for k in range(2):
        r = k + 4
        x = m.iloc[k - 2]
        s.set_row(r - 1, 28)
        s.write("A" + str(r), ["Baseline", "Compare"][k], text)
        s.write("B" + str(r), x.month, fmt("#2451DF", 13, "#DBEAFE", bold=True))
        s.data_validation(f"B{r}", {"validate": "list", "source": "=Periods"})
        for col, source, val in zip("CDE", "BCD", [x.gmv, x.orders, x.aov]):
            s.write_formula(
                col + str(r),
                f"=INDEX('KPI Calculations'!{source}4:{source}21,MATCH(B{r},Periods,0))",
                amt,
                val,
            )
    for j, (lab, f, v) in enumerate(
        [
            ("Change", "=C5-C4", 11875.60),
            ("Order effect", "=(D5-D4)*E4", 8421.818593),
            ("Basket effect", "=(E5-E4)*D5", 3453.781407),
        ]
    ):
        s.write(6, j * 2, lab, label)
        s.write_formula(6, 2 * j + 1, f, amt, v)
    for col, kind, n, title1, end in [
        ("B", "line", "Sales Analysis", "Sales by purchase month · R$", 20),
        ("C", "bar", "Product Analysis", "Top categories · R$", 10),
    ]:
        chart = b.add_chart({"type": kind})
        chart.add_series(
            {
                "categories": [n, 3, 0, end, 0],
                "values": [n, 3, ord(col) - 65, end, ord(col) - 65],
                "fill": {"color": "#0C8584"},
                "line": {
                    "color": "#2563EB" if kind == "line" else "#0C8584",
                    "width": 2,
                },
            }
        )
        chart.set_legend({"none": True})
        chart.set_title({"name": title1})
        chart.set_size({"width": 500, "height": 310})
        s.insert_chart("A10" if kind == "line" else "E10", chart)
    s.merge_range(
        "A27:H27",
        "Charts show the full reporting windows. Month selectors change the comparison above.",
        text,
    )
