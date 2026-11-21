# Programming 1 — Session 3: Café Till

## Completed Challenges

| Challenge | File | Status |
|---|---|---|
| 1 — Price Lookup | `c1_lookup.py` | Completed |
| 2 — Order Total with VAT | `c2_total.py` | Completed |
| 3 — Discounts & Loyalty | `c3_discount.py` | Completed |
| 4 — Cash Drawer & Change | `c4_change.py` | Completed |
| 5 — Receipt Printer | `c5_receipt.py` | Completed (solo) |
| 6 — Happy-Hour Engine | `c6_explain.py` | Completed (solo) |

**Collaboration:** I completed all six challenges independently. I did not pair with anyone on any challenge.

## Testing

I tested the programs against the assignment's acceptance examples and additional cases, including unknown item codes, empty order slots, customer discounts, happy hour, underpayment, receipt formatting, and zero subtotals. I also tested the implemented optional features, including tourist VAT exemption, midnight-spanning happy hour, receipt files, tips, and colored price explanations.

## Difficulties Encountered

- Applying customer discounts, happy-hour discounts, the big-spender bonus, and VAT in the required order.
- Working with integer cents for change calculations and displaying correctly formatted euro amounts.
- Formatting a multi-line receipt and price explanation without explicit loops.
- **Challenge 4 optional extension:** I implemented change-making without the 50-cent coin and investigated whether greedy change-making becomes suboptimal. I did not find a counterexample using the specified remaining denominations.

## Files and Usage

`menu.py` contains the shared café menu used by the challenges. All programs use Python's standard library and can be run from this directory, for example:

```bash
python c5_receipt.py
python c6_explain.py
```