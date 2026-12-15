import pytest, pandas as pd, io, json
from pathlib import Path
from src.pipeline import read, transform, rfm, cohort, file
from src.metrics import compare, export
from streamlit.testing.v1 import AppTest


@pytest.fixture
def frames(tmp_path):
    return read("demo", tmp_path)


@pytest.mark.parametrize(
    "source,key",
    [
        ("customers", "customer_id"),
        ("orders", "order_id"),
        ("products", "product_id"),
        ("sellers", "seller_id"),
    ],
)
def test_keys(frames, source, key):
    assert frames[source][key].is_unique and frames[source][key].notna().all()


@pytest.mark.parametrize("mode", ["olist", "demo"])
def test_reconcile(mode):
    p = Path("data/processed") / mode
    o = pd.read_parquet(p / "orders.parquet")
    d = o.query("status=='delivered'")
    i = pd.read_parquet(p / "items.parquet")
    assert set(i.order_id) <= set(o.order_id)
    assert d.gmv.sum() == pytest.approx(i[i.order_id.isin(d.order_id)].price.sum())
    assert len(d) == rfm(d).frequency.sum()
    assert rfm(d).buyer.is_unique
    assert cohort(d)[0].eq(1).all()
    assert d.late.dropna().isin([0, 1]).all()
    assert pd.read_parquet(p / "monthly.parquet").gmv.sum() == pytest.approx(
        d.gmv.sum()
    )
    assert len(list(Path("reports", mode, "sql").glob("*.csv"))) == 50
    assert pd.read_csv(f"reports/{mode}/sql/01.csv").iloc[0, 0] == pytest.approx(
        d.gmv.sum()
    )
    assert (pd.read_csv(f"models/{mode}/delay.csv").auc.between(0, 1)).all()
    fc = json.loads(Path(f"models/{mode}/forecast.json").read_text())
    assert fc["low"] <= fc["estimate"] <= fc["high"]


def test_repeat_import(frames, tmp_path):
    x = transform(frames, tmp_path)
    y = transform(frames, tmp_path)
    pd.testing.assert_frame_equal(x["orders"], y["orders"])


def test_fanout(frames, tmp_path):
    for k in ["orders", "order_items", "order_reviews", "order_payments"]:
        frames[k] = frames[k].query("order_id=='o4'").copy()
    frames["order_items"]["price"] = [60, 40]
    frames["order_items"]["freight_value"] = 0
    p = frames["order_payments"]
    frames["order_payments"] = pd.concat(
        [p.assign(payment_value=70), p.assign(payment_sequential=2, payment_value=30)]
    )
    x = frames["order_reviews"]
    frames["order_reviews"] = pd.concat([x, x.assign(review_id="second")])
    o = transform(frames, tmp_path)["orders"]
    assert len(o) == 1 and o.gmv.iloc[0] == 100 and o.amount.iloc[0] == 100


def test_bad(frames, tmp_path):
    frames["order_items"].loc[0, "price"] = -10
    frames["orders"].loc[1, "order_purchase_timestamp"] = pd.NaT
    out = transform(frames, tmp_path)
    assert (out["items"].price >= 0).all()
    assert "o1" not in set(out["orders"].order_id)
    assert out["orders"].query("status=='canceled'").late.isna().all()


def test_empty():
    assert compare(pd.DataFrame(columns=["month", "gmv"]), "a", "b") is None


def test_bridge():
    x = pd.read_parquet("data/processed/olist/orders.parquet").query(
        "status=='delivered'"
    )
    v = compare(x, "2018-06", "2018-07")
    assert v["volume"] + v["value"] == pytest.approx(11875.60)
    assert v["sales"] == pytest.approx(v["basket"] * v["orders"])


def test_export():
    assert pd.read_excel(io.BytesIO(export(pd.DataFrame({"a": [5]})))).iloc[0, 0] == 5


def test_navigation():
    app = AppTest.from_file(
        str(Path("app/main.py").resolve()), default_timeout=40
    ).run()
    assert not app.exception
    assert "867,953.46" in app.metric[0].value
    for name in app.radio[0].options:
        app.radio[0].set_value(name).run()
        assert not app.exception, name
