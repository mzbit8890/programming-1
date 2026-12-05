# Café Lambda — Session 4

Programming 1 — A Loops Workout

## Completed Challenges

| Challenge | Status | Stretch Tasks | Pair Partner |
|---|---|---|---|
| 1 — Orders of Any Size | Completed | 2/2 | None |
| 2 — Receipt of Any Length | Completed | 2/2 | None |
| 3 — Daily Sales Statistics | Completed | 2/2 | None |
| 4 — Revisit the Boss Fight | Completed | 2/2 | None |
| 5 — Stock Management | Completed | 2/2 | None |
| 6 — Simulating a Full Day | Completed | 3/3 | None |

## Difficulties Encountered

- **Challenge 1:** Moving from fixed-length orders in Session 3 to orders of any size required restructuring the calculation using loops. Particular attention was given to empty inputs and unknown item codes.

- **Challenge 2:** Maintaining the original receipt format while supporting any number of items required careful formatting. Grouping repeated items and sorting them by category without changing the subtotal was another important part.

- **Challenge 3:** Handling ties in the top-seller calculation and retaining categories with zero revenue required additional checks. Empty orders also had to be excluded from the average order value.

- **Challenge 4:** The main difficulty was replacing repetitive conditional blocks with a data-driven pricing pipeline while keeping the output identical to Session 3. Direct string comparisons helped verify that the original behaviour was preserved.

- **Challenge 5:** Managing stock in place and distinguishing fully served, partially served and rejected items required careful handling. Additional tests were used to verify restocking and prevent repeated warnings within a single run.

- **Challenge 6:** Combining stock management and pricing through nested loops required careful tracking of hourly and daily totals. The report was also checked to ensure that the saved file matched the terminal output.

## Testing

The provided acceptance examples and additional Stretch tests passed.

For Challenge 4, the Session 3 `build_explanation()` function contained 10 `if` statements. The Session 4 `explain_price()` function contains 1, with 3 additional `if` statements in the shared `pricing_steps()` function. All 1,152 extended byte-for-byte comparison tests passed for the tested Session 3 customer types.

The final Challenge 6 simulation produced 19 orders, 43 items sold and a gross revenue of 157.33 €.

The implementation uses Python's standard library and reuses `menu.py` from Session 3.

## Known Limitation

In Challenge 5, out-of-stock warning history resets between separate calls to `run_day()`.