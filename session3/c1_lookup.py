from menu import MENU

def price_of(code: str) -> float:
    """Return the item price or -1.0 if not found."""
    code = code.strip().upper()
    return MENU.get(code, {}).get("price", -1.0)

def name_of(code: str) -> str:
    """Return the item name or 'unknown' if not found."""
    code = code.strip().upper()
    return MENU.get(code, {}).get("name", "unknown")


def category_of(code: str) -> str:
    """Return the item category or 'unknown' if not found."""
    code = code.strip().upper()
    return MENU.get(code, {}).get("category", "unknown")


def describe(code: str) -> str:
    """Return the item description or 'unknown item'."""
    price = price_of(code)
    name = name_of(code)
    category = category_of(code)

    if price < 0:
        return "unknown item"
    else:
        return f"{name} ({category}), {price:.2f} €"


if __name__ == "__main__":
    code = input("Item code: ").strip()
    price = price_of(code)

    if price < 0:
        print("Unknown item.")
    else:
        # print(f"Name: {name_of(code)}")
        # print(f"Category: {category_of(code)}")
        print(f"That costs {price:.2f} €")
        # print(f"Description: {describe(code)}")

