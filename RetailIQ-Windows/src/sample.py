"""Create a reproducible, fictional marketplace using the published column names."""

from pathlib import Path
import numpy as np
import pandas as pd

names = [
    "orders",
    "customers",
    "order_items",
    "order_payments",
    "order_reviews",
    "products",
    "sellers",
    "geolocation",
    "translation",
]


def file(n):
    return (
        "product_category_name_translation.csv"
        if n == "translation"
        else "olist_" + n + "_dataset.csv"
    )


def generate():
    rng = np.random.default_rng(2027)
    dst = Path("data/sample")
    dst.mkdir(parents=True, exist_ok=True)
    rows = {k: [] for k in names}
    cities = [
        ("Sao Paulo", "SP", -23.55, -46.63),
        ("Salvador", "BA", -12.97, -38.50),
        ("Rio de Janeiro", "RJ", -22.9, -43.2),
        ("Curitiba", "PR", -25.4, -49.27),
    ]
    for j, (city, state, lat, lon) in enumerate(cities):
        rows["geolocation"].append([10000 + j, lat, lon, city, state])
        rows["sellers"].append([f"s{j}", 10000 + j, city, state])
    rows["translation"] = [
        ("livros", "books"),
        ("beleza", "beauty"),
        ("jardim", "garden"),
        ("casa", "home"),
    ]
    for j in range(40):
        rows["products"].append(
            [f"p{j}", rows["translation"][j % 4][0], 10, 50, 1, 1000, 20, 10, 20]
        )
    for j in range(3200):
        d = pd.Timestamp("2022-12-31") + pd.Timedelta(days=int(rng.integers(0, 734)))
        k = int(rng.integers(0, 4))
        city, state, *_ = cities[k]
        o, c = f"o{j}", f"c{j}"
        rows["customers"].append([c, f"b{rng.integers(2000)}", 10000 + k, city, state])
        ok = j % 19 != 0
        t = lambda n: d + pd.Timedelta(days=int(n))
        lag = rng.integers(3, 11) + k
        rows["orders"].append(
            [
                o,
                c,
                "delivered" if ok else "canceled",
                d,
                d,
                t(2) if ok else None,
                t(lag) if ok else None,
                t(10),
            ]
        )
        total = 0
        for ix in range(1, 2 + int(j % 4 == 0)):
            p = rng.integers(40)
            price = 20 + 3 * p
            total += price + 10
            rows["order_items"].append([o, ix, f"p{p}", f"s{p%4}", t(3), price, 10])
        rows["order_payments"].append(
            [o, 1, "credit_card" if j % 3 else "boleto", 1, total]
        )
        if ok:
            rows["order_reviews"].append(
                [
                    f"r{j}",
                    o,
                    2 if lag > 10 else 5,
                    None,
                    "atraso" if lag > 10 else "bom",
                    t(lag + 1),
                    t(lag + 2),
                ]
            )
    for n in names:
        pd.DataFrame(
            rows[n], columns=pd.read_csv(Path("data/raw") / file(n), nrows=0).columns
        ).to_csv(dst / file(n), index=False)


if __name__ == "__main__":
    generate()
