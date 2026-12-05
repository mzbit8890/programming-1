from datetime import date
from pathlib import Path

from c1_orders import order_subtotal
from c4_explain import final_price
from c5_stock import fulfil, INITIAL_STOCK


SCHEDULE: dict[int, list[list[str]]] = {
    9: [["E1", "F1"], ["E2"], ["E1", "E1", "F2"]],
    10: [["E3", "F3"], ["T1"]],
    11: [["E1", "F1", "W2"], ["E2", "E2"]],
    12: [["F2", "F2", "W1"], ["E1", "E1", "E1", "F1"]],
    13: [["T2", "F1"]],
    14: [["E1", "W2"], ["F3"]],
    15: [["E2", "E2"], ["E1", "F1", "F1", "W2"]],
    16: [["E3", "E3", "F3"], ["E1", "F2"],
         ["T1", "W1"], ["F1", "W2"]],
    17: [["E1", "F1"]],
}


def save_report(report: str) -> None:
    """Save the daily report to a dated text file."""
    folder = Path("reports")
    folder.mkdir(exist_ok=True)

    filename = folder / f"{date.today().isoformat()}.txt"
    filename.write_text(report + "\n", encoding="utf-8")


def simulate_day(
    schedule: dict[int, list[list[str]]],
    stock: dict[str, int]
) -> None:
    """Process hourly orders and print and save the daily report."""
    total_orders = 0
    total_items = 0
    gross_revenue = 0.0

    busiest_hour: int | None = None
    highest_revenue = -1.0

    lines = ["=== CAFÉ LAMBDA — DAILY REPORT ==="]

    for hour in sorted(schedule):
        hour_orders = len(schedule[hour])
        hour_items = 0
        hour_revenue = 0.0

        for order in schedule[hour]:
            served, missed = fulfil(order, stock)

            subtotal = order_subtotal(served)
            gross = final_price(subtotal, "regular", hour)

            hour_items += len(served)
            hour_revenue += gross

        hour_revenue = round(hour_revenue, 2)

        total_orders += hour_orders
        total_items += hour_items
        gross_revenue += hour_revenue

        if hour_revenue > highest_revenue:
            highest_revenue = hour_revenue
            busiest_hour = hour

        bar = "#" * hour_orders
        note = " (happy hour)" if 15 <= hour <= 17 else ""

        lines.append(
            f"{hour:02d}:00 {bar:<5} orders={hour_orders}  "
            f"items={hour_items:<2} revenue={hour_revenue:6.2f} €{note}"
        )

    stock_parts: list[str] = []

    for code, quantity in stock.items():
        stock_parts.append(f"{code}={quantity}")

    lines.append("-" * 34)
    lines.append(f"Total orders : {total_orders}")
    lines.append(f"Total items  : {total_items}")
    lines.append(f"Stock left   : {', '.join(stock_parts)}")
    lines.append(f"Gross revenue: {gross_revenue:.2f} €")

    if busiest_hour is None:
        lines.append("Busiest hour : None")
    else:
        lines.append(
            f"Busiest hour : {busiest_hour:02d}:00 ({highest_revenue:.2f} €)"
        )

    lines.append("=" * 34)

    report = "\n".join(lines)

    print(report)
    save_report(report)


if __name__ == "__main__":
    simulate_day(SCHEDULE, dict(INITIAL_STOCK))