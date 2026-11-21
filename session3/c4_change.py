from functools import lru_cache

def take_coin(remaining: int, denomination: int, change: dict[int, int]) -> int:
    """Add the largest possible count of one denomination."""
    count = remaining // denomination
    if count > 0:
        change[denomination] = count
    return remaining % denomination


def change_breakdown(amount_cents: int, include_50: bool) -> dict[int, int]:
    """Return a change breakdown, optionally excluding 50-cent coins."""
    if amount_cents <= 0:
        return {}

    change = {}
    remaining = take_coin(amount_cents, 500, change)
    remaining = take_coin(remaining, 200, change)
    remaining = take_coin(remaining, 100, change)

    if include_50:
        remaining = take_coin(remaining, 50, change)

    remaining = take_coin(remaining, 20, change)
    remaining = take_coin(remaining, 10, change)
    remaining = take_coin(remaining, 5, change)
    remaining = take_coin(remaining, 2, change)
    remaining = take_coin(remaining, 1, change)

    return change


def make_change(amount_cents: int) -> dict[int, int]:
    """Return the fewest notes and coins for the given cents."""
    return change_breakdown(amount_cents, True)


def change_for(price: float, paid: float) -> dict[int, int] | None:
    """Return change breakdown, or None if the customer underpaid."""
    price_cents = round(price * 100)
    paid_cents = round(paid * 100)

    if paid_cents < price_cents:
        return None

    return make_change(paid_cents - price_cents)


def add_piece(text: str, change: dict[int, int], denomination: int) -> str:
    """Append a denomination to a formatted change description."""
    count = change.get(denomination, 0)

    if count == 0:
        return text

    if denomination >= 100:
        label = f"{denomination // 100}€"
    else:
        label = f"{denomination}¢"

    piece = f"{count} × {label}"

    if text:
        return text + ", " + piece
    return piece


def format_change(change: dict[int, int]) -> str:
    """Format a breakdown without using loops."""
    text = ""
    text = add_piece(text, change, 500)
    text = add_piece(text, change, 200)
    text = add_piece(text, change, 100)
    text = add_piece(text, change, 50)
    text = add_piece(text, change, 20)
    text = add_piece(text, change, 10)
    text = add_piece(text, change, 5)
    text = add_piece(text, change, 2)
    text = add_piece(text, change, 1)
    return text


def make_change_skipping_50(amount_cents: int) -> dict[int, int]:
    """Return change without using a 50-cent coin."""
    return change_breakdown(amount_cents, False)


@lru_cache(maxsize=None)
def optimal_coin_count_no_50(amount_cents: int) -> int:
    """Find the minimum coin count without using 50-cent coins."""
    if amount_cents == 0:
        return 0

    best = 1 + optimal_coin_count_no_50(amount_cents - 1)

    if amount_cents >= 2:
        best = min(best, 1 + optimal_coin_count_no_50(amount_cents - 2))

    if amount_cents >= 5:
        best = min(best, 1 + optimal_coin_count_no_50(amount_cents - 5))

    if amount_cents >= 10:
        best = min(best, 1 + optimal_coin_count_no_50(amount_cents - 10))

    if amount_cents >= 20:
        best = min(best, 1 + optimal_coin_count_no_50(amount_cents - 20))

    if amount_cents >= 100:
        best = min(best, 1 + optimal_coin_count_no_50(amount_cents - 100))

    if amount_cents >= 200:
        best = min(best, 1 + optimal_coin_count_no_50(amount_cents - 200))

    if amount_cents >= 500:
        best = min(best, 1 + optimal_coin_count_no_50(amount_cents - 500))

    return best


def find_counterexample_no_50(amount_cents: int = 1,
                              maximum: int = 200) -> int | None:
    """Find an amount where greedy uses more coins than necessary."""
    if amount_cents > maximum:
        return None

    greedy = make_change_skipping_50(amount_cents)
    greedy_count = sum(greedy.values())

    optimal_count = optimal_coin_count_no_50(amount_cents)

    if greedy_count > optimal_count:
        return amount_cents

    return find_counterexample_no_50(amount_cents + 1, maximum)



if __name__ == "__main__":
    price = float(input("Price (€): "))
    paid = float(input("Paid (€): "))

    change = change_for(price, paid)

    if change is None:
        print("Underpaid: not enough money.")
    else:
        change_cents = round(paid * 100) - round(price * 100)
        print(f"Change: {change_cents / 100:.2f} €")

        if change:
            print(f"Breakdown: {format_change(change)}")
        else:
            print("No change needed.")



# Challenge 4 - Stretch 2: Counterexample explanation
#
# I implemented make_change_skipping_50() to calculate change
# without using the 50-cent coin.
#
# The remaining denominations are 500, 200, 100, 20, 10, 5, 2, and 1.
# I compared the greedy method with the minimum number of coins
# for amounts from 1 to 200 cents, but I could not find a counterexample.
#
# For example, 88 cents requires 7 coins using the greedy method,
# and the optimal solution also requires 7 coins.
#
# Therefore, I could not demonstrate a case where greedy uses
# more coins than necessary with these denominations.
# The question may have intended a different set of coins.