from menu import MENU


def calculate_order(
    codes: list[str]
) -> tuple[float, float, list[str]]:
    """Return subtotal, total and unknown item codes."""
    subtotal = 0.0
    unknown_codes: list[str] = []

    for code in codes:
        code = code.strip().upper()

        if code in MENU:
            subtotal += MENU[code]["price"]
        elif code != "":
            unknown_codes.append(code)

    subtotal = round(subtotal, 2)
    total = round(subtotal * 1.19, 2)

    return subtotal, total, unknown_codes


def order_subtotal(codes: list[str]) -> float:
    """Return the subtotal of all valid ordered items."""
    subtotal, _, _ = calculate_order(codes)
    return subtotal


def order_total(codes: list[str]) -> float:
    """Return the total including 19% VAT."""
    _, total, _ = calculate_order(codes)
    return total


def subtotal_by_category(
    codes: list[str]
) -> dict[str, float]:
    """Calculate the subtotal for each menu category."""
    category_totals = {
        "coffee": 0.0,
        "tea": 0.0,
        "food": 0.0,
        "drink": 0.0
    }

    for code in codes:
        code = code.strip().upper()

        if code in MENU:
            category = MENU[code]["category"]
            price = MENU[code]["price"]

            category_totals[category] += price

    for category in category_totals:
        category_totals[category] = round(
            category_totals[category], 2
        )

    return category_totals


def main() -> None:
    """Accept customer orders and display the bill."""
    codes: list[str] = []

    print("Welcome to Cafe Lambda!")
    print("Press Enter on an empty line to finish.")

    while True:
        code = input("Enter item code: ").strip().upper()

        if code == "":
            break

        codes.append(code)

    subtotal, total, unknown_codes = calculate_order(codes)

    for code in unknown_codes:
        print(f"Warning: Unknown item code {code}")

    category_totals = subtotal_by_category(codes)

    print("\n--- Category-wise Subtotal ---")

    for category, amount in category_totals.items():
        print(f"{category.capitalize():<10}: {amount:.2f} €")

    print("------------------------------")
    print(f"Subtotal:       {subtotal:.2f} €")
    print(f"VAT (19%):      {total - subtotal:.2f} €")
    print(f"Total with VAT: {total:.2f} €")


if __name__ == "__main__":
    main()