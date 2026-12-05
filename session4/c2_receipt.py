from datetime import datetime
from menu import MENU


CATEGORY_ORDER = ("coffee", "tea", "food", "drink")

DENOMINATIONS = (
    (500, "5€"),
    (200, "2€"),
    (100, "1€"),
    (50, "50¢"),
    (20, "20¢"),
    (10, "10¢"),
    (5, "5¢"),
    (2, "2¢"),
    (1, "1¢")
)


def money_line(label: str, amount: float) -> str:
    """Return one aligned receipt line with a euro amount."""
    return f"  {label:<17}{amount:>5.2f} €"


# Challenge 2 - Mandatory item rendering

def render_items(codes: list[str]) -> tuple[str, float]:
    """Return formatted receipt items and their subtotal."""
    lines: list[str] = []
    subtotal = 0.0

    for code in codes:
        code = code.strip().upper()

        if code in MENU:
            name = MENU[code]["name"]
            price = MENU[code]["price"]

            lines.append(money_line(name, price))
            subtotal += price

    block_text = "\n".join(lines)

    return block_text, round(subtotal, 2)


# Stretch 1 - Group identical items

def group_items(codes: list[str]) -> dict[str, int]:
    """Count the quantity of each valid ordered item."""
    quantities: dict[str, int] = {}

    for code in codes:
        code = code.strip().upper()

        if code in MENU:
            quantities[code] = quantities.get(code, 0) + 1

    return quantities


# Stretch 2 - Sort grouped items by category

def render_grouped_items(
    codes: list[str]
) -> tuple[str, float]:
    """Return grouped receipt items sorted by category."""
    quantities = group_items(codes)
    lines: list[str] = []
    subtotal = 0.0

    for category in CATEGORY_ORDER:
        for code, quantity in quantities.items():
            item = MENU[code]

            if item["category"] == category:
                name = item["name"]
                amount = round(item["price"] * quantity, 2)

                label = f"{quantity} × {name}"
                lines.append(money_line(label, amount))

                subtotal += amount

    return "\n".join(lines), round(subtotal, 2)


# Discount functions adapted from Session 3

def customer_discount(subtotal: float, customer: str) -> float:
    """Apply the discount based on customer type."""
    customer = customer.strip().lower()

    if customer == "student":
        return subtotal * 0.90
    elif customer == "staff":
        return subtotal * 0.75

    return subtotal


def happy_hour_discount(
    amount: float,
    hour: int,
    start: int = 15,
    end: int = 17
) -> float:
    """Apply 15% discount during happy hour."""
    if start <= end:
        happy_hour = start <= hour <= end
    else:
        happy_hour = hour >= start or hour <= end

    if happy_hour:
        return amount * 0.85

    return amount


def big_spender_bonus(amount: float) -> float:
    """Subtract 2 euros when the remaining amount is at least 20."""
    if amount >= 20.00:
        return amount - 2.00

    return amount


def calculate_payment(
    subtotal: float,
    customer: str,
    hour: int
) -> tuple[list[tuple[str, float]], float, float]:
    """Calculate discounts, VAT and final payment."""
    customer = customer.strip().lower()
    subtotal = max(subtotal, 0.0)

    discounts: list[tuple[str, float]] = []

    # Preserve the Session 3 calculation order.
    after_customer = customer_discount(subtotal, customer)

    after_happy_hour = happy_hour_discount(
        after_customer, hour
    )

    after_bonus = big_spender_bonus(after_happy_hour)

    # Round displayed values, not intermediate calculations.
    shown_subtotal = round(subtotal, 2)
    shown_customer = round(after_customer, 2)
    shown_happy_hour = round(after_happy_hour, 2)
    shown_bonus = round(after_bonus, 2)

    if after_customer < subtotal:
        if customer == "student":
            discounts.append((
                "Student -10%",
                round(shown_subtotal - shown_customer, 2)
            ))

        elif customer == "staff":
            discounts.append((
                "Staff -25%",
                round(shown_subtotal - shown_customer, 2)
            ))

    if after_happy_hour < after_customer:
        discounts.append((
            "Happy hour -15%",
            round(shown_customer - shown_happy_hour, 2)
        ))

    if after_bonus < after_happy_hour:
        discounts.append((
            "Big-spender -2€",
            round(shown_happy_hour - shown_bonus, 2)
        ))

    # Preserve the original tourist VAT rule.
    vat_rate = 0.0 if customer == "tourist" else 0.19

    total = max(0.0, round(after_bonus * (1 + vat_rate), 2))
    vat = round(total - shown_bonus, 2)

    return discounts, vat, total


# Change calculation adapted from Session 3 using a loop

def render_change(change: float) -> str:
    """Return the change breakdown using euro denominations."""
    cents = round(change * 100)
    lines: list[str] = []

    if cents <= 0:
        return ""

    for denomination, label in DENOMINATIONS:
        quantity, cents = divmod(cents, denomination)

        if quantity > 0:
            lines.append(f"    {quantity} × {label}")

    return "\n".join(lines)


def validate_order(
    codes: list[str],
    customer: str,
    hour: int
) -> bool:
    """Validate the order, customer type and opening hour."""
    if not 0 <= hour <= 23:
        print("Invalid hour. Please enter a number between 0 and 23.")
        return False

    customer = customer.strip().lower()

    if customer not in ("student", "staff", "regular", "tourist"):
        print(f"Warning: Unknown customer type {customer}")

    unknown = False

    for code in codes:
        code = code.strip().upper()

        if code and code not in MENU:
            print(f"Warning: Unknown item code {code}")
            unknown = True

    if unknown:
        print("Transaction declined.")
        return False

    return True


def print_amount(label: str, amount: float) -> None:
    """Print an aligned monetary value."""
    print(money_line(label, amount))


def print_receipt_block(
    block_text: str,
    subtotal: float,
    customer: str,
    hour: int,
    paid: float
) -> None:
    """Print the receipt header, items, payment and change."""
    customer = customer.strip().lower()

    discounts, vat, total = calculate_payment(
        subtotal, customer, hour
    )

    price_cents = round(total * 100)
    paid_cents = round(paid * 100)

    if paid_cents < price_cents:
        print("Underpaid: transaction declined.")
        return

    change_cents = paid_cents - price_cents
    change = change_cents / 100

    timestamp = datetime.now().replace(hour=hour)

    print("=" * 30)
    print("       CAFÉ LAMBDA")
    print(f"  {timestamp.strftime('%Y-%m-%d %H:%M')}")
    print("-" * 30)

    if block_text:
        print(block_text)

    print("-" * 30)

    print_amount("Subtotal", subtotal)

    for label, amount in discounts:
        print_amount(label, -amount)

    if customer == "tourist":
        print_amount("VAT 0%", vat)
    else:
        print_amount("VAT 19%", vat)

    print_amount("TOTAL", total)
    print_amount("Paid", paid)
    print_amount("Change", change)

    change_text = render_change(change)

    if change_text:
        print(change_text)

    print("=" * 30)


# Challenge 2 - Mandatory full receipt

def print_receipt(
    codes: list[str],
    customer: str,
    hour: int,
    paid: float
) -> None:
    """Print a complete receipt for an order of any length."""
    if not validate_order(codes, customer, hour):
        return

    block_text, subtotal = render_items(codes)

    print_receipt_block(
        block_text, subtotal, customer, hour, paid
    )


# Challenge 2 - Complete grouped and sorted receipt

def print_grouped_receipt(
    codes: list[str],
    customer: str,
    hour: int,
    paid: float
) -> None:
    """Print a grouped receipt sorted by menu category."""
    if not validate_order(codes, customer, hour):
        return

    block_text, subtotal = render_grouped_items(codes)

    print_receipt_block(
        block_text, subtotal, customer, hour, paid
    )

# Demonstrate the mandatory receipt example

if __name__ == "__main__":
    print_receipt(
        codes=["E1", "E1", "F1", "F1", "W2"],
        customer="student",
        hour=9,
        paid=20.00
    )