from collections.abc import Iterator


def is_student(amount: float, customer: str, hour: int) -> bool:
    """Check whether the customer is a student."""
    return customer == "student"


def apply_student(amount: float, customer: str, hour: int) -> float:
    """Apply the 10% student discount."""
    return amount * 0.90


def is_staff(amount: float, customer: str, hour: int) -> bool:
    """Check whether the customer is a staff member."""
    return customer == "staff"


def apply_staff(amount: float, customer: str, hour: int) -> float:
    """Apply the 25% staff discount."""
    return amount * 0.75


def is_happy_hour(amount: float, customer: str, hour: int) -> bool:
    """Check whether happy hour applies."""
    return 15 <= hour <= 17


def apply_happy_hour(amount: float, customer: str, hour: int) -> float:
    """Apply the 15% happy-hour discount."""
    return amount * 0.85


def is_big_spender(amount: float, customer: str, hour: int) -> bool:
    """Check the amount after the previous discounts."""
    return amount >= 20.0


def apply_big_spender(amount: float, customer: str, hour: int) -> float:
    """Subtract the 2 euro big-spender bonus."""
    return amount - 2.0

def pricing_steps(
    subtotal: float, customer: str, hour: int
) -> Iterator[tuple[str, float, float]]:
    """Process the discount pipeline and VAT."""
    customer = customer.strip().lower()
    running = max(subtotal, 0.0)

    for label, applies, apply in STEPS:
        if applies(running, customer, hour):
            new = apply(running, customer, hour)

            if new < running:
                yield label, new - running, new

            running = new

    if customer != "tourist":
        total = max(0.0, round(running * 1.19, 2))
        yield "VAT (19%)", total - running, total


def format_line(label: str, delta: float, amount: float) -> str:
    """Format a calculation step as in Session 3."""
    if label == "VAT (19%)":
        prefix = " + "
    else:
        prefix = " - "

    return f"{prefix}{label}: {delta:+.2f} € → {amount:.2f} €"


def explain_price(subtotal: float, customer: str, hour: int) -> str:
    """Return a step-by-step explanation of the final price."""
    subtotal = max(subtotal, 0.0)

    if subtotal == 0:
        return "Subtotal: 0.00 €\nFINAL: 0.00 €"

    lines = [f"Subtotal: {subtotal:.2f} €"]
    running = subtotal

    for label, delta, new in pricing_steps(subtotal, customer, hour):
        lines.append(format_line(label, delta, new))
        running = new

    lines.append(f"FINAL: {round(running, 2):.2f} €")

    return "\n".join(lines)


# Stretch 2 - Reuse the same pricing pipeline

def final_price(subtotal: float, customer: str, hour: int) -> float:
    """Return the final price after discounts and VAT."""
    running = max(subtotal, 0.0)

    for label, delta, new in pricing_steps(subtotal, customer, hour):
        running = new

    return max(0.0, round(running, 2))


# Additional discount for testing Stretch 1

def is_senior(amount: float, customer: str, hour: int) -> bool:
    """Check whether the customer is a senior."""
    return customer == "senior"


def apply_senior(amount: float, customer: str, hour: int) -> float:
    """Apply a 5% senior discount."""
    return amount * 0.95


STEPS = [
    ("Student discount (-10%)", is_student, apply_student),
    ("Staff discount (-25%)", is_staff, apply_staff),
    ("Senior discount (-5%)", is_senior, apply_senior),
    ("Happy hour (-15%)", is_happy_hour, apply_happy_hour),
    ("Big-spender bonus (-2.00 €)", is_big_spender, apply_big_spender),
]


if __name__ == "__main__":
    subtotal = float(input("Subtotal (€): "))
    customer = input("Customer type: ").strip().lower()
    hour = int(input("Hour (0-23): "))

    if not 0 <= hour <= 23:
        print("Invalid hour. Please enter a number between 0 and 23.")
    else:
        if customer not in ("student", "staff", "regular", "tourist", "senior"):
            print(f"Warning: Unknown customer type {customer}")

        print(explain_price(subtotal, customer, hour))