import pandas as pd
import io


def compare(x, left, right):
    a, b = [x.loc[x.month == m, "gmv"] for m in (left, right)]
    if not len(a) or not len(b):
        return None
    return {
        "sales": b.sum(),
        "orders": len(b),
        "basket": b.mean(),
        "change": b.sum() - a.sum(),
        "volume": (len(b) - len(a)) * a.mean(),
        "value": (b.mean() - a.mean()) * len(b),
        "diff": len(b) - len(a),
        "basket_diff": b.mean() - a.mean(),
    }


def export(t):
    b = io.BytesIO()
    with pd.ExcelWriter(
        b,
        engine="xlsxwriter",
        engine_kwargs={
            "options": {"strings_to_formulas": False, "strings_to_urls": False}
        },
    ) as writer:
        t.to_excel(writer, index=False, sheet_name="Selection")
        writer.sheets["Selection"].set_column(0, len(t.columns) - 1, 21)
    return b.getvalue()
