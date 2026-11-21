from c3_discount import (
    customer_discount,
    happy_hour_discount,
    big_spender_bonus,
    final_price,
)

GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"


def format_step(step: tuple[str, float, float], colored: bool = False) -> str:
    """Format one calculation step, optionally with terminal color."""
    label, difference, running_total = step

    if label == "VAT (19%)":
        prefix = " + "
        color = RED
    else:
        prefix = " - "
        color = GREEN

    line = f"{prefix}{label}: {difference:+.2f} € → {running_total:.2f} €"

    if colored:
        return color + line + RESET
    return line


def build_explanation(subtotal: float, customer: str, hour: int,
                      colored: bool = False) -> str:
    """Collect calculation steps as tuples and format an explanation."""
    customer = customer.strip().lower()
    subtotal = max(subtotal, 0.0)

    if subtotal == 0:
        return "Subtotal: 0.00 €\nFINAL: 0.00 €"

    steps: list[tuple[str, float, float]] = []

    a = customer_discount(subtotal, customer)

    if a < subtotal:
        if customer == "student":
            label = "Student discount (-10%)"
        else:
            label = "Staff discount (-25%)"

        steps.append((label, a - subtotal, a))

    b = happy_hour_discount(a, hour)

    if b < a:
        steps.append(("Happy hour (-15%)", b - a, b))

    c = big_spender_bonus(b)

    if c < b:
        steps.append(("Big-spender bonus (-2.00 €)", c - b, c))

    total = final_price(subtotal, customer, hour)

    if customer != "tourist":
        steps.append(("VAT (19%)", total - c, total))

    lines = [f"Subtotal: {subtotal:.2f} €"]

    if len(steps) > 0:
        lines.append(format_step(steps[0], colored))
    if len(steps) > 1:
        lines.append(format_step(steps[1], colored))
    if len(steps) > 2:
        lines.append(format_step(steps[2], colored))
    if len(steps) > 3:
        lines.append(format_step(steps[3], colored))

    lines.append(f"FINAL: {total:.2f} €")

    return "\n".join(lines)


def explain_price(subtotal: float, customer: str, hour: int) -> str:
    """Return the exact plain-text price explanation."""
    return build_explanation(subtotal, customer, hour)


def explain_price_colored(subtotal: float, customer: str, hour: int) -> str:
    """Return an explanation with green discounts and red VAT."""
    return build_explanation(subtotal, customer, hour, True)



if __name__ == "__main__":
    subtotal = float(input("Subtotal (€): "))
    customer = input("Customer type: ").strip().lower()
    hour = int(input("Hour (0-23): "))

    if hour < 0 or hour > 23:
        print("Invalid hour. Please enter a number between 0 and 23.")
    else:
        if customer not in ("student", "staff", "regular", "tourist"):
            print(f"Warning: Unknown customer type {customer}")

        print(explain_price_colored(subtotal, customer, hour))

