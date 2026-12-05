from menu import MENU
from c1_orders import order_subtotal


INITIAL_STOCK: dict[str, int] = {
    "E1": 20, "E2": 15, "E3": 10,
    "T1": 12, "T2": 12,
    "F1": 8, "F2": 6, "F3": 4,
    "W1": 20, "W2": 15,
}


ORDERS: list[list[str]] = [
    ["F3", "F3", "F3"],
    ["F3", "F3"],
    ["E1", "X9", "E1"],
    ["F2"] * 7,
]


def fulfil(
    order: list[str],
    stock: dict[str, int]
) -> tuple[list[str], list[str]]:
    """Serve available items and return served and missed items."""
    served: list[str] = []
    missed: list[str] = []

    for code in order:
        code = code.strip().upper()

        if code in MENU and stock.get(code, 0) > 0:
            stock[code] -= 1
            served.append(code)
        else:
            missed.append(code)

    return served, missed


# Stretch 2 - Warn once per out-of-stock item

def warn_out_of_stock(
    missed: list[str],
    stock: dict[str, int],
    warned_items: set[str]
) -> None:
    """Print a warning for each newly rejected out-of-stock product."""
    for code in missed:
        if code in MENU and stock.get(code, 0) == 0:
            if code not in warned_items:
                print(f"Warning: {code} ({MENU[code]['name']}) is out of stock.")
                warned_items.add(code)


def run_day(
    orders: list[list[str]],
    stock: dict[str, int]
) -> dict:
    """Process all orders and return the daily sales statistics."""
    summary = {
        "served_orders": 0,
        "fully_served": 0,
        "partially_served": 0,
        "rejected_items": 0,
        "revenue": 0.0
    }

    warned_items: set[str] = set()

    for order in orders:
        served, missed = fulfil(order, stock)

        if served:
            summary["served_orders"] += 1

            if missed:
                summary["partially_served"] += 1
            else:
                summary["fully_served"] += 1

        summary["rejected_items"] += len(missed)
        summary["revenue"] += order_subtotal(served)

        warn_out_of_stock(missed, stock, warned_items)

    summary["revenue"] = round(summary["revenue"], 2)

    return summary


# Stretch 1 - Replenish stock

def restock(
    stock: dict[str, int],
    additions: dict[str, int]
) -> None:
    """Add delivered quantities to the existing stock."""
    for code, quantity in additions.items():
        code = code.strip().upper()

        if code in MENU and quantity > 0:
            stock[code] = stock.get(code, 0) + quantity


def print_summary(summary: dict) -> None:
    """Print the stock management statistics."""
    print("=" * 40)
    print("CAFÉ LAMBDA - STOCK MANAGEMENT".center(40))
    print("=" * 40)

    print(f"{'Served orders:':<28}{summary['served_orders']:>10}")
    print(f"{'Fully served:':<28}{summary['fully_served']:>10}")
    print(f"{'Partially served:':<28}{summary['partially_served']:>10}")
    print(f"{'Rejected items:':<28}{summary['rejected_items']:>10}")
    print(f"{'Net revenue:':<28}{summary['revenue']:>8.2f} €")

    print("=" * 40)


def demonstrate_restock() -> None:
    """Demonstrate restocking between two halves of the day."""
    stock = dict(INITIAL_STOCK)
    midpoint = len(ORDERS) // 2

    morning = run_day(ORDERS[:midpoint], stock)

    restock(stock, {"F3": 5, "F2": 3})

    afternoon = run_day(ORDERS[midpoint:], stock)

    print("Morning summary:", morning)
    print("Afternoon summary:", afternoon)
    print("Remaining stock:", stock)


if __name__ == "__main__":
    stock = dict(INITIAL_STOCK)

    summary = run_day(ORDERS, stock)
    print_summary(summary)

    print("\nRemaining stock:")

    for code, quantity in stock.items():
        print(f"{code}: {quantity}")