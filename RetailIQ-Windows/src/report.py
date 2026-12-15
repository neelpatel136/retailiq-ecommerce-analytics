import pandas as pd, argparse, json
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4


def generate(mode, asof=None):
    source = Path("data/processed") / mode
    dest = Path("reports") / mode
    dest.mkdir(parents=True, exist_ok=True)
    d = pd.read_parquet(source / "orders.parquet").query("status=='delivered'")
    cutoff = pd.Timestamp(asof) if asof else d.day.max()
    d = d[d.day <= cutoff]
    if d.empty:
        raise ValueError("No purchases through selected day")
    pdf = Canvas(str(dest / "summary.pdf"), pagesize=A4)
    pdf.setFillColorRGB(0.06, 0.16, 0.31)
    pdf.rect(0, 700, 595, 142, fill=1, stroke=0)
    pdf.setFillColorRGB(1, 1, 1)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(
        42, 796, "RETAILIQ    /    " + mode.upper() + "    /    PURCHASE DATES"
    )
    pdf.setFont("Helvetica-Bold", 25)
    pdf.drawString(42, 742, "Delivered sales to " + str(cutoff.date()))
    for j, (label, freq) in enumerate(
        [("Daily", "D"), ("Weekly", "W"), ("Monthly", "MS")]
    ):
        table = d.groupby(pd.Grouper(key="day", freq=freq)).agg(
            orders=("order_id", "size"),
            gmv=("gmv", "sum"),
            aov=("gmv", "mean"),
            late=("late", "mean"),
        )
        table.to_csv(dest / (label.lower() + ".csv"))
        y = 658 - 191 * j
        pdf.setFillColorRGB(0.08, 0.38, 0.59)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(42, y, label + "   /   most recent periods")
        pdf.setFillColorRGB(0.06, 0.16, 0.31)
        pdf.setFont("Courier", 11)
        pdf.drawString(
            42,
            y - 28,
            "Date            Orders        Sales (BRL)      Basket       Late",
        )
        for n, (day, x) in enumerate(table.dropna(subset=["aov"]).tail(5).iterrows()):
            pdf.drawString(
                42,
                y - 50 - n * 22,
                f"{day.date()}  {x.orders:10,.0f} {x.gmv:18,.2f} {x.aov:11,.2f} {x.late:10.1%}",
            )
    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        42,
        86,
        "Weeks end on Sunday. Month labels are start dates. Boundary periods can be partial.",
    )
    pdf.drawString(
        42,
        68,
        "Snapshot delivery status. Sales exclude freight. Late share excludes missing delivery dates.",
    )
    pdf.drawString(
        42, 50, "Olist Brazil, CC BY-NC-SA 4.0. Demo mode uses fictional orders."
    )
    pdf.save()


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--mode", choices=["demo", "olist"], default="demo")
    a.add_argument("--asof")
    args = a.parse_args()
    generate(args.mode, args.asof)
