from c1_lookup import price_of

def add_vat(net: float, rate: float = 0.19) -> float:
    """Return the amount after VAT, rounded to two decimal places."""
    return round(net * (1 + rate), 2)

def valid_price(code: str) -> float: 
    """Return zero if the item code is empty or unknown."""
    price = price_of(code)
    
    if price < 0:
        price = 0.0
    return price    


def order_total(*codes: str) -> float:
    """Return the total for any number of items, including 19% VAT."""
    subtotal = sum(map(valid_price, codes))
    return add_vat(subtotal)

if __name__ == "__main__":
    code1 = input("First item code: ")
    code2 = input("Second item code: ")
    code3 = input("Third item code: ")
    
    if code1.strip() and price_of(code1) < 0:
        print(f"Warning: Unknown item code {code1.strip()}")
    if code2.strip() and price_of(code2) < 0:
        print(f"Warning: Unknown item code {code2.strip()}")
    if code3.strip() and price_of(code3) < 0:
        print(f"Warning: Unknown item code {code3.strip()}")
        
    total = order_total(code1, code2, code3)
    print(f"Total with VAT: {total:.2f} €")      
    
           
        