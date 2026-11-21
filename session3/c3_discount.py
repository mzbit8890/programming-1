from c2_total import add_vat

def customer_discount(subtotal: float, customer: str) -> float:
    """Apply the discount based on customer type."""
    customer = customer.strip().lower()

    if customer == "student":
        return subtotal * 0.90
    elif customer == "staff":
        return subtotal * 0.75
    else:
        return subtotal


def happy_hour_discount(amount: float, hour: int, start: int = 15, end: int = 17) -> float:
    """Apply 15% discount during happy hour, including midnight cases."""
    if start <= end:
        happy_hour = start <= hour <= end
    else:
        happy_hour = hour >= start or hour <= end

    if happy_hour:
        return amount * 0.85
    return amount


def big_spender_bonus(amount: float) -> float:
    """Subtract 2 euros if the remaining amount is at least 20 euros."""
    if amount >= 20:
        return amount - 2.0
    return amount


def final_price(subtotal: float, customer: str, hour: int) -> float:
    """Calculate the final price after all discounts and VAT."""
    customer = customer.strip().lower()

    a = customer_discount(max(subtotal, 0.0), customer)
    b = happy_hour_discount(a, hour)
    c = big_spender_bonus(b)

    if customer == "tourist":
        return max(0.0, add_vat(c, 0.0))

    return max(0.0, add_vat(c))


if __name__ == "__main__":
    subtotal = float(input("Subtotal (€): "))
    customer = input("Customer type: ").strip().lower()
    hour = int(input("Hour (0-23): "))

    if customer not in ("student", "staff", "regular", "tourist"):
        print(f"Warning: Unknown customer type {customer}")

    if hour < 0 or hour > 23:
        print("Invalid hour. Please enter a number between 0 and 23.")
    else:
        total = final_price(subtotal, customer, hour)
        print(f"Final price: {total:.2f} €")