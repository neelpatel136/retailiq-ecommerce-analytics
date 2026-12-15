"""Full refresh. All paths relative to repository root."""

import argparse, hashlib, time, logging, json
from pathlib import Path
import pandas as pd
import numpy as np
from src.sample import names, file


def read(mode, out):
    data, stats, fields = {}, [], []
    for name in names:
        path = Path("data", "raw" if mode == "olist" else "sample", file(name))
        ref = pd.read_csv(Path("data/sample", file(name)), nrows=0)
        x = pd.read_csv(
            path,
            encoding="utf-8-sig",
            usecols=list(ref.columns),
            dtype={c: str for c in ref if "prefix" in c},
        )
        orig = len(x)
        for c in x:
            if c.endswith(("_date", "_at", "_timestamp")):
                x[c] = pd.to_datetime(x[c], errors="coerce", format="mixed")
            fields.append(
                [
                    name,
                    c,
                    str(x[c].dtype),
                    x[c].isna().sum(),
                    round(x[c].isna().mean() * 100, 2),
                    c.replace("_", " "),
                ]
            )
        x = x.drop_duplicates().copy()
        stats.append(
            [
                name,
                orig,
                len(x.columns),
                orig - len(x),
                len(x),
                int(x.isna().sum().sum()),
                hashlib.sha256(path.read_bytes()).hexdigest(),
            ]
        )
        data[name] = x
    pd.DataFrame(
        fields, columns=["source", "field", "type", "missing", "missing_pct", "label"]
    ).to_csv(out / "dictionary.csv", index=False)
    pd.DataFrame(
        stats,
        columns=[
            "source",
            "raw_rows",
            "columns",
            "exact_duplicates",
            "unique_rows",
            "null_cells",
            "sha256",
        ],
    ).to_csv(out / "quality.csv", index=False)
    return data


def transform(data, out):
    orders, c, it, pay, rev, pr, se, geo, tr = [data[n] for n in names]
    for frame, keys in [
        (orders, ["order_id"]),
        (c, ["customer_id"]),
        (it, ["order_id", "order_item_id"]),
        (pay, ["order_id", "payment_sequential"]),
        (pr, ["product_id"]),
        (se, ["seller_id"]),
    ]:
        if frame[keys].isna().any().any() or frame.duplicated(keys).any():
            raise ValueError("Missing or conflicting key " + str(keys))

    def clean(x, mask, reason):
        x.loc[~mask].assign(reason=reason).to_csv(
            out / ("reject_" + reason + ".csv"), index=False
        )
        return x.loc[mask].copy()

    orders.order_status = orders.order_status.str.strip().str.lower()
    orders = clean(
        orders,
        orders.order_purchase_timestamp.notna()
        & orders.customer_id.isin(c.dropna(subset=["customer_unique_id"]).customer_id)
        & orders.order_status.isin(
            [
                "delivered",
                "canceled",
                "unavailable",
                "shipped",
                "invoiced",
                "approved",
                "processing",
                "created",
            ]
        ),
        "invalid_order",
    )
    it = clean(
        it,
        it.order_id.isin(orders.order_id)
        & it.product_id.isin(pr.product_id)
        & it.seller_id.isin(se.seller_id)
        & it.price.ge(0)
        & it.freight_value.ge(0),
        "invalid_item",
    )
    pay = clean(
        pay,
        pay.order_id.isin(orders.order_id) & pay.payment_value.ge(0),
        "invalid_payment",
    )
    rev = clean(
        rev,
        rev.order_id.isin(orders.order_id) & rev.review_score.between(1, 5),
        "invalid_review",
    )
    pr = pr.merge(tr, how="left", validate="m:1")
    pr["category"] = pr.product_category_name_english.fillna(
        pr.product_category_name
    ).fillna("unknown")
    items = it.merge(pr[["product_id", "category"]], validate="m:1").rename(
        columns={
            "order_item_id": "line",
            "product_id": "product",
            "seller_id": "seller",
            "freight_value": "freight",
        }
    )[["order_id", "line", "product", "category", "seller", "price", "freight"]]
    items["price"] = items.price.round(2)
    g = (
        geo.groupby("geolocation_zip_code_prefix")[
            ["geolocation_lat", "geolocation_lng"]
        ]
        .median()
        .reset_index()
    )
    c = c.merge(
        g,
        how="left",
        left_on="customer_zip_code_prefix",
        right_on="geolocation_zip_code_prefix",
        validate="m:1",
    )
    o = orders.merge(c, on="customer_id", validate="m:1").rename(
        columns={
            "customer_unique_id": "buyer",
            "order_status": "status",
            "customer_state": "state",
            "customer_city": "city",
            "order_purchase_timestamp": "purchased",
            "order_delivered_customer_date": "arrived",
            "order_estimated_delivery_date": "promised",
            "order_delivered_carrier_date": "dispatched",
            "geolocation_lat": "lat",
            "geolocation_lng": "lon",
        }
    )
    o["city"] = o.city.str.strip().str.title()
    o = o[
        [
            "order_id",
            "buyer",
            "status",
            "city",
            "state",
            "purchased",
            "dispatched",
            "arrived",
            "promised",
            "lat",
            "lon",
        ]
    ]
    for col, start, end in [
        ("days", "purchased", "arrived"),
        ("processing", "purchased", "dispatched"),
        ("transit", "dispatched", "arrived"),
    ]:
        v = (o[end] - o[start]).dt.total_seconds() / 86400
        o[col] = v.where(v >= 0)
    o["late"] = (
        (o.arrived.dt.normalize() > o.promised.dt.normalize())
        .astype(float)
        .where(o.days.notna() & o.promised.notna() & o.status.eq("delivered"))
    )
    o["month"] = o.purchased.dt.strftime("%Y-%m")
    o["day"] = o.purchased.dt.normalize()
    pay = pay.rename(
        columns={
            "payment_type": "method",
            "payment_value": "amount",
            "payment_installments": "installments",
            "payment_sequential": "seq",
        }
    )
    rev["complaint"] = (
        rev.review_comment_message.fillna("")
        .str.lower()
        .str.extract("(atras|demor|defeito|quebrad|falt|errad)", expand=False)
        .map(
            {
                "atras": "delay",
                "demor": "wait",
                "defeito": "defect",
                "quebrad": "broken",
                "falt": "missing",
                "errad": "wrong",
            }
        )
        .fillna("unclassified")
    )
    reviews = rev[
        ["order_id", "review_id", "review_score", "complaint", "review_creation_date"]
    ].rename(columns={"review_score": "rating"})
    for agg in [
        items.groupby("order_id").agg(
            gmv=("price", "sum"), freight=("freight", "sum"), units=("line", "size")
        ),
        pay.groupby("order_id").amount.sum(),
        reviews.groupby("order_id").rating.mean(),
    ]:
        o = o.join(agg, on="order_id", validate="1:1")
    if o.loc[o.status == "delivered", "gmv"].isna().any():
        raise ValueError("Delivered orders without valid items. Inspect rejected rows.")
    o[["gmv", "freight", "units"]] = o[["gmv", "freight", "units"]].fillna(0)
    assert abs(o.gmv.sum() - items.price.sum()) < 0.001
    o = o.sort_values("purchased")
    return dict(orders=o, items=items, payments=pay, reviews=reviews)


def rfm(d):
    s = (
        d.groupby("buyer")
        .agg(
            first_day=("day", "min"),
            last_day=("day", "max"),
            frequency=("order_id", "size"),
            monetary=("gmv", "sum"),
        )
        .reset_index()
    )
    s["recency"] = (d.day.max() - s.last_day).dt.days + 1
    top = s.monetary.ge(s.monetary.quantile(0.9))
    repeat = s.frequency.gt(1)
    s["segment"] = np.select(
        [
            s.recency > 365,
            (s.recency > 180) & repeat,
            top & repeat,
            repeat,
            top,
            s.recency <= 60,
        ],
        ["Inactive", "At risk", "Champions", "Loyal", "High value", "New"],
        "Occasional",
    )
    return s


def cohort(d):
    f = d[["buyer", "month"]].drop_duplicates().copy()
    f["cohort"] = f.groupby("buyer").month.transform("min")
    f["age"] = pd.to_datetime(f.month).dt.to_period("M").astype(
        "int64"
    ) - pd.to_datetime(f.cohort).dt.to_period("M").astype("int64")
    ct = f.groupby(["cohort", "age"]).size().unstack()
    observed = pd.PeriodIndex(f.month.unique(), freq="M")
    start = pd.PeriodIndex(ct.index, freq="M")
    ct = ct.reindex(columns=range(int(max(ct.columns)) + 1))
    for age in ct.columns:
        ct.loc[(start + age).isin(observed), age] = ct.loc[
            (start + age).isin(observed), age
        ].fillna(0)
    return ct.div(ct[0], axis=0)


def run(mode):
    out = Path("data/processed", mode)
    out.mkdir(exist_ok=True, parents=True)
    start = time.time()
    data = read(mode, out)
    tables = transform(data, out)
    o = tables["orders"]
    d = o[o.status == "delivered"]
    tables["customers"] = rfm(d)
    tables["monthly"] = (
        d.groupby("month")
        .agg(
            gmv=("gmv", "sum"),
            orders=("order_id", "size"),
            aov=("gmv", "mean"),
            late=("late", "mean"),
            rating=("rating", "mean"),
        )
        .reset_index()
    )
    tables["monthly"]["complete"] = (
        tables["monthly"].month.between("2017-02", "2018-07")
        if mode == "olist"
        else tables["monthly"].month.between("2023-01", "2024-12")
    )
    for k, x in tables.items():
        x.to_parquet(out / (k + ".parquet"), index=False)
    cohort(d).to_csv(out / "cohorts.csv")
    log = dict(
        mode=mode,
        utc=pd.Timestamp.now(tz="UTC").isoformat(),
        seconds=round(time.time() - start, 2),
        orders=len(o),
        delivered=len(d),
        gmv=round(float(d.gmv.sum()), 2),
        range=[str(o.day.min()), str(o.day.max())],
    )
    print(log)
    (out / "run.json").write_text(json.dumps(log, indent=2))
    with open(out / "history.jsonl", "a") as f:
        f.write(json.dumps(log) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["demo", "olist"], default="demo")
    run(p.parse_args().mode)
