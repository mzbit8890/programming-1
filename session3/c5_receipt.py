from datetime import datetime
from pathlib import Path

from c1_lookup import price_of, name_of
from c3_discount import (
    customer_discount,
    happy_hour_discount,
    big_spender_bonus,
    final_price,
)
from c4_change import change_for


def money_line(label: str, amount: float) -> str:
    """Create one aligned receipt line with a euro amount."""
    return f"  {label:<17}{amount:>5.2f} €"


def add_item_line(lines: list[str], code: str) -> None:
    """Add an item to the receipt unless its slot is empty."""
    if code.strip():
        lines.append(money_line(name_of(code), price_of(code)))


def add_coin_line(lines: list[str], change: dict[int, int], coin: int) -> None:
    """Add one denomination line if the change uses it."""
    count = change.get(coin, 0)

    if count > 0:
        if coin >= 100:
            lines.append(f"    {count} × {coin // 100}€")
        else:
            lines.append(f"    {count} × {coin}¢")


def print_receipt(code1: str, code2: str, code3: str,
                  customer: str, hour: int, paid: float,
                  change_to_return: float | None = None) -> None:
    """Print a café receipt and save it to a timestamped text file.

    If change_to_return is specified, the remaining money is a tip.
    """
    customer = customer.strip().lower()

    if hour < 0 or hour > 23:
        print("Invalid hour. Please enter a number between 0 and 23.")
        return

    if customer not in ("student", "staff", "regular", "tourist"):
        print(f"Warning: Unknown customer type {customer}")

    unknown = False

    if code1.strip() and price_of(code1) < 0:
        print(f"Warning: Unknown item code {code1.strip()}")
        unknown = True
    if code2.strip() and price_of(code2) < 0:
        print(f"Warning: Unknown item code {code2.strip()}")
        unknown = True
    if code3.strip() and price_of(code3) < 0:
        print(f"Warning: Unknown item code {code3.strip()}")
        unknown = True

    if unknown:
        print("Transaction declined.")
        return

    subtotal = max(price_of(code1), 0.0) + max(price_of(code2), 0.0) + max(price_of(code3), 0.0)

    after_customer = customer_discount(subtotal, customer)
    after_happy_hour = happy_hour_discount(after_customer, hour)
    after_bonus = big_spender_bonus(after_happy_hour)
    total = final_price(subtotal, customer, hour)

    # Rounded values for consistent receipt display
    shown_subtotal = round(subtotal, 2)
    shown_customer = round(after_customer, 2)
    shown_happy_hour = round(after_happy_hour, 2)
    shown_bonus = round(after_bonus, 2)

    full_change = change_for(total, paid)

    if full_change is None:
        print("Underpaid: transaction declined.")
        return

    change_due_cents = round(paid * 100) - round(total * 100)

    if change_to_return is None:
        change_cents = change_due_cents
        change = full_change
    else:
        change_cents = round(change_to_return * 100)

        if change_cents < 0 or change_cents > change_due_cents:
            print("Invalid change amount: transaction declined.")
            return

        change = change_for(0.0, change_cents / 100)

    tip_cents = change_due_cents - change_cents

    now = datetime.now()

    lines = [
        "=" * 30,
        "       CAFÉ LAMBDA",
        f"  {now.strftime('%Y-%m-%d %H:%M')}",
        "-" * 30,
    ]

    add_item_line(lines, code1)
    add_item_line(lines, code2)
    add_item_line(lines, code3)

    lines.append("-" * 30)
    lines.append(money_line("Subtotal", shown_subtotal))

    if after_customer < subtotal:
        if customer == "student":
            lines.append(money_line("Student -10%", shown_customer - shown_subtotal))
        elif customer == "staff":
            lines.append(money_line("Staff -25%", shown_customer - shown_subtotal))

    if after_happy_hour < after_customer:
        lines.append(money_line("Happy hour -15%", shown_happy_hour - shown_customer))

    if after_bonus < after_happy_hour:
        lines.append(money_line("Big-spender -2€", shown_bonus - shown_happy_hour))

    if customer == "tourist":
        lines.append(money_line("VAT 0%", total - shown_bonus))
    else:
        lines.append(money_line("VAT 19%", total - shown_bonus))

    lines.append(money_line("TOTAL", total))
    lines.append(money_line("Paid", paid))

    if tip_cents > 0:
        lines.append(money_line("Tip", tip_cents / 100))

    lines.append(money_line("Change", change_cents / 100))

    add_coin_line(lines, change, 500)
    add_coin_line(lines, change, 200)
    add_coin_line(lines, change, 100)
    add_coin_line(lines, change, 50)
    add_coin_line(lines, change, 20)
    add_coin_line(lines, change, 10)
    add_coin_line(lines, change, 5)
    add_coin_line(lines, change, 2)
    add_coin_line(lines, change, 1)

    lines.append("=" * 30)
    lines.append(f"    Thank you, {customer}!")
    lines.append("=" * 30)

    receipt = "\n".join(lines)
    print(receipt)

    Path("receipts").mkdir(exist_ok=True)
    filename = now.strftime("%Y%m%d_%H%M%S_%f") + ".txt"
    (Path("receipts") / filename).write_text(receipt + "\n", encoding="utf-8")


if __name__ == "__main__":
    code1 = input("First item code: ")
    code2 = input("Second item code: ")
    code3 = input("Third item code: ")
    customer = input("Customer type: ")
    hour = int(input("Hour (0-23): "))
    paid = float(input("Paid (€): "))

    print_receipt(code1, code2, code3, customer, hour, paid)
