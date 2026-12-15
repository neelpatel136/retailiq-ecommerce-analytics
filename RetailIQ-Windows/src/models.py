"""Reproducible forecasts and classification backtests."""

import sys, json
from pathlib import Path
import numpy as np
import pandas as pd
import joblib
from sklearn.metrics import (
    silhouette_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    roc_auc_score,
)
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestClassifier
from threadpoolctl import threadpool_limits


def fit(mode):
    path = Path("data/processed") / mode
    dest = Path("models") / mode
    dest.mkdir(parents=True, exist_ok=True)
    d = pd.read_parquet(path / "orders.parquet").query("status=='delivered'")
    m = pd.read_parquet(path / "monthly.parquet").query("complete")
    w = d[d.month.isin(m.month)].set_index("day").gmv.resample("W-SUN").sum().iloc[1:-1]
    forecast = pd.DataFrame(
        {
            "actual": w,
            "previous_week": w.shift(),
            "mean_4": w.shift().rolling(4).mean(),
            "exponential": w.shift().ewm(alpha=0.35, adjust=False).mean(),
        }
    ).dropna()
    errors = {}
    for col in forecast.columns[1:]:
        delta = (forecast[col] - forecast.actual).tail(12)
        errors[col] = dict(
            MAE=delta.abs().mean(),
            RMSE=np.sqrt(delta.pow(2).mean()),
            WAPE=delta.abs().sum() / forecast.actual.tail(12).sum(),
            MAPE=(delta.abs() / forecast.actual.tail(12).replace(0, np.nan)).mean(),
        )
    best = min(errors, key=lambda k: errors[k]["MAE"])
    nextval = {
        "previous_week": w.iloc[-1],
        "mean_4": w.tail(4).mean(),
        "exponential": w.ewm(alpha=0.35, adjust=False).mean().iloc[-1],
    }[best]
    q = (forecast[best] - forecast.actual).abs().iloc[:-12].quantile(0.9)
    fc = dict(
        method=best,
        next_week_end=str((w.index[-1] + pd.Timedelta(7, "D")).date()),
        estimate=float(nextval),
        low=max(0, float(nextval - q)),
        high=float(nextval + q),
        test=errors,
    )
    (dest / "forecast.json").write_text(json.dumps(fc, indent=2))
    forecast.to_csv(dest / "weeks.csv")
    r = pd.read_parquet(path / "customers.parquet")
    X = np.log1p(r[["recency", "frequency", "monetary"]])
    scores = []
    for k in range(2, 6):
        km = make_pipeline(StandardScaler(), KMeans(k, random_state=42, n_init=5)).fit(
            X
        )
        z = km[0].transform(X)
        scores.append(
            [
                k,
                km[1].inertia_,
                silhouette_score(z, km[1].labels_, sample_size=1600, random_state=42),
            ]
        )
    pd.DataFrame(scores, columns=["k", "inertia", "silhouette"]).to_csv(
        dest / "elbow.csv", index=False
    )
    km = make_pipeline(
        StandardScaler(),
        KMeans(max(scores, key=lambda a: a[2])[0], random_state=42, n_init=5),
    ).fit(X)
    r["cluster"] = km.predict(X)
    r.groupby("cluster").agg(
        customers=("buyer", "size"),
        days=("recency", "mean"),
        orders=("frequency", "mean"),
        value=("monetary", "mean"),
    ).to_csv(dest / "clusters.csv")
    joblib.dump(km, dest / "clusters.joblib")
    a = d.dropna(subset=["late", "promised"]).sort_values("purchased").copy()
    a["promise_days"] = (a.promised - a.day).dt.days
    a["weekday"] = a.day.dt.weekday
    cutoff = a.purchased.iloc[int(len(a) * 0.8)]
    train = a.arrived.lt(cutoff) & a.purchased.lt(cutoff)
    test = a.purchased.ge(cutoff)
    fields = ["gmv", "freight", "units", "promise_days", "weekday"]
    X = a[fields]
    y = a.late.astype(int)
    metrics = []
    for name, model in [
        (
            "logistic",
            make_pipeline(
                StandardScaler(), LogisticRegression(class_weight="balanced")
            ),
        ),
        (
            "forest",
            RandomForestClassifier(
                n_estimators=45, max_depth=7, class_weight="balanced", random_state=42
            ),
        ),
    ]:
        model.fit(X[train], y[train])
        truth = y[test]
        pred = model.predict(X[test])
        metrics.append(
            [
                name,
                cutoff,
                int(train.sum()),
                len(truth),
                truth.mean(),
                precision_score(truth, pred, zero_division=0),
                recall_score(truth, pred),
                f1_score(truth, pred),
                roc_auc_score(truth, model.predict_proba(X[test])[:, 1]),
                str(confusion_matrix(truth, pred).tolist()),
            ]
        )
        joblib.dump(model, dest / (name + ".joblib"), compress=3)
    pd.DataFrame(
        metrics,
        columns=[
            "model",
            "cutoff",
            "train",
            "test",
            "late_share",
            "precision",
            "recall",
            "f1",
            "auc",
            "matrix",
        ],
    ).to_csv(dest / "delay.csv", index=False)
    print(mode, best, round(nextval, 2))


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        fit(sys.argv[1] if len(sys.argv) > 1 else "demo")
