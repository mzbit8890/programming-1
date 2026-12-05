from menu import MENU
from c1_orders import order_subtotal


ORDERS: list[list[str]] = [
    ["E1", "F1"],
    ["E2", "E2", "F2"],
    ["T1"],
    ["E1", "E1", "F1", "F1", "W2"],
    ["X9", "F3"],
    []
]


def total_revenue(orders: list[list[str]]) -> float:
    """Return the total net revenue for all orders."""
    revenue = 0.0

    for order in orders:
        revenue += order_subtotal(order)

    return round(revenue, 2)


def items_sold(orders: list[list[str]]) -> dict[str, int]:
    """Count the number of units sold for each valid item."""
    sold: dict[str, int] = {}

    for order in orders:
        for code in order:
            code = code.strip().upper()

            if code in MENU:
                sold[code] = sold.get(code, 0) + 1

    return sold


def top_seller(orders: list[list[str]]) -> str | None:
    """Return the most-sold item, breaking ties alphabetically."""
    sold = items_sold(orders)

    best_code = None
    best_count = 0

    for code in sorted(sold):
        if sold[code] > best_count:
            best_code = code
            best_count = sold[code]

    return best_code


def revenue_by_category(
    orders: list[list[str]]
) -> dict[str, float]:
    """Return the net revenue for each menu category."""
    revenue = {
        "coffee": 0.0,
        "tea": 0.0,
        "food": 0.0,
        "drink": 0.0
    }

    for order in orders:
        for code in order:
            code = code.strip().upper()

            if code in MENU:
                category = MENU[code]["category"]
                price = MENU[code]["price"]

                revenue[category] += price

    for category in revenue:
        revenue[category] = round(revenue[category], 2)

    return revenue


# Stretch 1

def average_order_value(orders: list[list[str]]) -> float:
    """Return the average value of non-empty orders."""
    count = 0

    for order in orders:
        if order:
            count += 1

    if count == 0:
        return 0.0

    return round(total_revenue(orders) / count, 2)


# Stretch 2

def print_summary(orders: list[list[str]]) -> None:
    """Print the daily sales statistics in a fixed-width report."""
    revenue = total_revenue(orders)
    sold = items_sold(orders)
    best = top_seller(orders)
    categories = revenue_by_category(orders)
    average = average_order_value(orders)

    print("=" * 40)
    print("CAFÉ LAMBDA - DAILY SUMMARY".center(40))
    print("=" * 40)

    print(f"{'Total revenue:':<28}{revenue:>9.2f} €")
    print(f"{'Average order value:':<28}{average:>9.2f} €")

    print("\nItems sold:")

    for code in sorted(sold):
        name = MENU[code]["name"]
        print(f"  {code:<5}{name:<25}{sold[code]:>5}")

    print()

    if best is None:
        print("Top seller: None")
    else:
        print(f"Top seller: {best} - {MENU[best]['name']}")

    print("\nRevenue by category:")

    for category, amount in categories.items():
        print(f"  {category.capitalize():<26}{amount:>9.2f} €")

    print("=" * 40)


if __name__ == "__main__":
    print_summary(ORDERS)