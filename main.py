from pathlib import Path
import json, sys
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))
from src.metrics import compare, export
from src.pipeline import rfm, cohort

st.set_page_config(
    page_title="RetailIQ • Sales intelligence", layout="wide", page_icon="📊"
)
st.markdown(
    """<style>
.block-container{padding:2.3rem 3.2rem 3rem;max-width:1600px}header[data-testid=stHeader]{background:transparent}
[data-testid=stSidebar]{border-right:1px solid #e0e6ef;min-width:250px!important;max-width:268px!important}
[data-testid=stSidebar] [data-testid=stVerticalBlock]{gap:12px}
[data-testid=stSidebar] [role=radiogroup] label{padding:5px 9px;border-radius:7px;width:100%;cursor:pointer}
[data-testid=stSidebar] [role=radiogroup] label:has(input:checked){background:#eaf1ff;color:#174bb4;font-weight:600}
[data-testid=stMetric],[data-testid=stPlotlyChart]{background:white;border:1px solid #e2e8f0;border-radius:14px;padding:14px 18px}
[data-testid=stMetricValue]{font-size:1.64rem;font-weight:650}
.kicker{font-size:11px;font-weight:700;letter-spacing:1.8px;color:#2761c9}
.brand{font-size:25px;font-weight:800;letter-spacing:-1px;margin-bottom:5px}
.brand span{color:#2563eb}.insight{margin-bottom:15px;background:#122c4c;color:white;padding:20px 24px;border-radius:12px;font-size:16px;line-height:1.6}
.insight b{color:#83e0dc}h1{font-size:2.15rem!important;letter-spacing:-1px}
@media(max-width:750px){.block-container{padding:4rem 1rem}}
</style>""",
    unsafe_allow_html=True,
)
pages = [
    "Overview",
    "Sales analytics",
    "Customer intelligence",
    "Product analytics",
    "Geography",
    "Delivery",
    "Sellers",
    "Payments",
    "Reviews",
    "Predictions",
    "Data quality",
    "Business insights",
    "About",
]
with st.sidebar:
    st.markdown(
        '<div class="brand"><span>◩</span> Retail<span>IQ</span></div>',
        unsafe_allow_html=True,
    )
    mode = st.selectbox(
        "Dataset",
        ["olist", "demo"],
        format_func=lambda m: "Olist  /  Brazil" if m == "olist" else "Synthetic demo",
    )
    page = st.radio("Workspaces", pages, label_visibility="collapsed")
    st.caption("BRL  ·  Purchase dates\n\nCC BY-NC-SA 4.0  /  Olist")
path = PROJECT / "data" / "processed" / mode
models = PROJECT / "models" / mode
if not (path / "run.json").exists():
    st.info(
        "Choose Synthetic demo, or import the CSV files using the steps in README.md."
    )
    st.stop()
meta = json.loads((path / "run.json").read_text())


@st.cache_data(show_spinner="Reading validated tables…")
def load(path, stamp):
    return [
        pd.read_parquet(path / (k + ".parquet"))
        for k in ["orders", "items", "customers", "payments", "reviews", "monthly"]
    ]


o, it, c, p, r, m = load(path, meta["utc"])
st.markdown(
    '<div class="kicker">RETAILIQ &nbsp; / &nbsp; '
    + (
        "OLIST BRAZIL &nbsp; • &nbsp; HISTORICAL"
        if mode == "olist"
        else "FICTIONAL DEMO"
    )
    + "</div>",
    unsafe_allow_html=True,
)
j = pages.index(page)
st.title("What changed sales?" if j == 0 else page)
if j == 12:
    st.markdown(
        "RetailIQ measures delivered merchandise value in Brazilian reais. Freight and payment amounts are separate. One buyer may have several orders.\n\n[Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · Adapted under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Demo orders are fictional. See docs for definitions and limitations."
    )
    st.json(meta)
    st.stop()


def money(x):
    return f"R$ {x:,.2f}"


def draw(fig, title):
    fig.update_layout(
        title=dict(text=title, font_size=16, x=0.02),
        height=315,
        margin=dict(l=10, r=15, t=55, b=15),
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#36516E",
        showlegend=False,
    )
    fig.update_xaxes(title=None, showgrid=False)
    fig.update_yaxes(title=None, gridcolor="#edf1f7")
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})


def bar(t, x, y, title):
    draw(px.bar(t, x=x, y=y, color_discrete_sequence=["#127f88"]), title)


def line(t, x, y, title):
    f = px.area(t, x=x, y=y, markers=True)
    f.update_traces(line_color="#2563eb", fillcolor="rgba(37,99,235,.09)")
    draw(f, title)


def grid(t):
    if t.empty:
        st.info("No matching rows.")
        return
    search = st.text_input(
        "Search results", placeholder="Type a value to narrow the table"
    )
    if search:
        t = t[
            t.astype(str)
            .apply(lambda x: x.str.contains(search, regex=False, case=False))
            .any(axis=1)
        ]
    n = st.number_input("Page · 25 rows", 1, max(1, (len(t) + 24) // 25))
    st.dataframe(t.iloc[(n - 1) * 25 : n * 25], hide_index=True, width="stretch")
    x, y, z = st.columns(3)
    x.download_button(
        "Export CSV", t.to_csv(index=False).encode("utf-8-sig"), mode + "-selection.csv"
    )
    if y.checkbox("Prepare Excel"):
        y.download_button("Download Excel", export(t), "selection.xlsx")
    z.caption(f'{len(t):,} rows · {meta["utc"][:10]} refresh')


if j == 10:
    st.json(meta)
    st.dataframe(
        pd.read_csv(path / "quality.csv").drop(columns="sha256"), hide_index=True
    )
    grid(pd.read_csv(path / "dictionary.csv"))
    st.stop()
if j == 9:
    fc = json.loads((models / "forecast.json").read_text())
    st.caption(
        "Full dataset · one-week historical forecast after the last eligible Sunday. The band uses earlier absolute errors."
    )
    st.metric("Week ending " + fc["next_week_end"], money(fc["estimate"]))
    st.write(fc["method"], money(fc["low"]) + " – " + money(fc["high"]))
    w = pd.read_csv(models / "weeks.csv").tail(20)
    figure = px.line(w, x="day", y=["actual", fc["method"]])
    figure.update_traces(selector=dict(name="actual"), line_color="#1c48cc")
    draw(figure, "Weekly sales  /  actual vs one-week estimates")
    st.dataframe(pd.DataFrame(fc["test"]).T)
    st.subheader("Late delivery • held-out orders")
    st.dataframe(pd.read_csv(models / "delay.csv"), hide_index=True)
    st.caption(
        "Review precision before acting. A high recall can hide many false alerts."
    )
    st.write("Customer groups from K-means")
    st.dataframe(pd.read_csv(models / "clusters.csv"), hide_index=True)
    st.stop()
if st.sidebar.button("Reset filters"):
    for key in list(st.session_state):
        if key.startswith("filter"):
            del st.session_state[key]
    st.rerun()
months = m.loc[m.complete, "month"].tolist()
states = sorted(o.state.dropna().unique())
a, b, h = st.columns([1, 1, 1.3])
if j == 0:
    left = a.selectbox("Baseline month", months, len(months) - 2, key="filterA" + mode)
    right = b.selectbox(
        "Comparison month",
        [x for x in months if x != left],
        len(months) - 2,
        key="filterB" + mode,
    )
else:
    period = a.date_input(
        "Purchase dates", (o.day.min().date(), o.day.max().date()), key="filterD" + mode
    )
    if len(period) != 2:
        st.stop()
    o = o[o.day.between(*map(pd.Timestamp, period))]
    city = b.selectbox(
        "City", ["All"] + sorted(o.city.dropna().unique()), key="filterC" + mode
    )
    if city != "All":
        o = o[o.city == city]
state = h.selectbox("Customer state", ["All"] + states, key="filterS" + mode)
if state != "All":
    o = o[o.state == state]
d = o[o.status == "delivered"]
if d.empty:
    st.info("No delivered orders here. Widen the selection.")
    st.stop()
i = it[it.order_id.isin(d.order_id)]
t = (
    d.groupby("month")
    .agg(
        gmv=("gmv", "sum"),
        orders=("order_id", "size"),
        aov=("gmv", "mean"),
        buyers=("buyer", "nunique"),
        days=("days", "mean"),
        late=("late", "mean"),
        rating=("rating", "mean"),
    )
    .reset_index()
)
if j == 0:
    v = compare(d, left, right)
    if not v:
        st.warning("Both months need delivered orders.")
        st.stop()
    a, b, h = st.columns(3)
    a.metric("Delivered sales · BRL", money(v["sales"]), money(v["change"]))
    b.metric("Orders", f"{v['orders']:,}", f"{v['diff']:+,}")
    h.metric("Average basket", money(v["basket"]), money(v["basket_diff"]))
    st.markdown(
        f"""<div class="insight"><b>Sales bridge</b> &nbsp; • &nbsp; The change in order count contributed <b>{money(v['volume'])}</b> at the original basket value. The change in average spend contributed <b>{money(v['value'])}</b>.</div>""",
        unsafe_allow_html=True,
    )
    a, b = st.columns([1.45, 1])
    with a:
        line(
            t[t.month.isin(months)],
            "month",
            "gmv",
            "Delivered sales  /  all complete months",
        )
    with b:
        q = (
            i[i.order_id.isin(d[d.month == right].order_id)]
            .groupby("category")
            .price.sum()
            .nlargest(6)
            .sort_values()
            .reset_index()
        )
        q.category = q.category.str.replace("_", " ").str.slice(0, 20)
        draw(
            px.bar(
                q,
                y="category",
                x="price",
                orientation="h",
                color_discrete_sequence=["#0e8a8e"],
            ),
            "Top categories  /  " + right,
        )
    st.caption(
        "Purchase month · Item prices exclude freight. The trend gives full context for the selected state. Partial months are excluded."
    )
    with st.expander("Reproduce this comparison in PostgreSQL"):
        sql = (
            (PROJECT / "sql" / "comparison.sql")
            .read_text()
            .replace(
                "a.month<b.month", "a.month='" + left + "' AND b.month='" + right + "'"
            )
            .replace("2018-06", left)
            .replace("2018-07", right)
        )
        if state != "All" and state.isalpha():
            sql = sql.replace("WHERE month", f"WHERE state='{state}' AND month")
        st.code(sql, language="sql")
    t = t[t.month.isin([left, right])]
elif j == 1:
    status = st.selectbox(
        "Order status for volume breakdown", ["All"] + list(o.status.unique())
    )
    z = o if status == "All" else o[o.status == status]
    bar(
        z.groupby("month").size().reset_index(name="placed"),
        "month",
        "placed",
        "Order volume · " + status,
    )
    st.caption("The following charts always use delivered orders.")
    line(t, "month", "gmv", "Delivered sales · BRL")
    bar(t, "month", "orders", "Delivered orders")
elif j == 2:
    t = rfm(d)
    st.caption(
        "Buyer history is recalculated for this selection. Age 0 is the first purchase month. Blank cells have no observed period."
    )
    bar(
        t.segment.value_counts().reset_index(),
        "segment",
        "count",
        "RFM segments · selected history",
    )
    draw(
        px.imshow(
            cohort(d).iloc[-12:, :12], color_continuous_scale="Blues", aspect="auto"
        ),
        "Retention · first 12 months, last 12 cohorts",
    )
    sel = st.multiselect("Segment", t.segment.unique())
    if sel:
        t = t[t.segment.isin(sel)]
    t = t.drop(columns="buyer")
elif j in [3, 6]:
    col = "category" if j == 3 else "seller"
    sub = st.multiselect(col.title(), sorted(i[col].unique()))
    if sub:
        i = i[i[col].isin(sub)]
    t = (
        i.groupby(col)
        .agg(
            gmv=("price", "sum"),
            orders=("order_id", "nunique"),
            units=("line", "size"),
            freight=("freight", "sum"),
        )
        .sort_values("gmv", ascending=False)
        .reset_index()
    )
    bar(t.head(10), col, "gmv", "Leading groups · BRL")
    if sub:
        st.dataframe(i.groupby("product").price.sum().nlargest(15))
elif j == 4:
    t = (
        d.groupby("state")
        .agg(
            gmv=("gmv", "sum"),
            orders=("order_id", "size"),
            buyers=("buyer", "nunique"),
            days=("days", "mean"),
            freight=("freight", "mean"),
            lat=("lat", "median"),
            lon=("lon", "median"),
        )
        .sort_values("gmv", ascending=False)
        .reset_index()
    )
    bar(t, "state", "gmv", "Delivered sales by state")
    if st.checkbox("Show online base map · aggregated locations"):
        st.map(t.dropna(), latitude="lat", longitude="lon", size=30000)
elif j == 5:
    st.metric("Late share", f"{d.late.mean():.1%}")
    line(t, "month", "days", "Mean delivery days")
    bar(
        d.groupby("late").rating.mean().reset_index(),
        "late",
        "rating",
        "Review score · 0 on time, 1 late",
    )
elif j == 7:
    y = p[p.order_id.isin(o.order_id)]
    sel = st.multiselect("Payment method", y.method.unique())
    if sel:
        y = y[y.method.isin(sel)]
    t = (
        y.groupby(["method", "installments"])
        .amount.agg(["size", "sum", "mean"])
        .reset_index()
    )
    bar(
        t.groupby("method")["sum"].sum().reset_index(),
        "method",
        "sum",
        "Recorded payments · all statuses",
    )
elif j == 8:
    y = r[r.order_id.isin(o.order_id)]
    bar(
        y.rating.value_counts().reset_index(),
        "rating",
        "count",
        "Review records · all statuses",
    )
    t = y.groupby("complaint").rating.agg(["size", "mean"]).reset_index()
    st.caption(
        "First keyword match in Portuguese comments. Unclassified includes blank comments."
    )
elif j == 11:
    st.write(
        f"**Concentration.** {d.groupby('state').gmv.sum().idxmax()} leads the selection. Compare order counts before changing the regional budget."
    )
    st.write(
        f"**Customer value.** {d.buyer.value_counts().gt(1).mean():.1%} of buyers in this window ordered again. Test a follow-up offer with a control group."
    )
    if d.groupby("late").rating.count().gt(0).sum() < 2:
        st.info("Both delivery groups need rated orders to make a comparison.")
    else:
        st.write(
            f"**Delivery.** Late orders averaged {d[d.late==1].rating.mean():.2f} stars, versus {d[d.late==0].rating.mean():.2f} on-time. Compare like-for-like routes before inferring a cause."
        )
    st.download_button(
        "Download selection report", t.to_csv(index=False), "monthly-report.csv"
    )
grid(t)
