# SWYNEX - Task 1: Clean Transaction Records

## What I did
Cleaned the raw retail sales data (525 rows) for profitability analysis using Python.

## Cleaning decisions
1. Removed 25 exact duplicate rows - Same order_id and all columns identical.
2. Removed 10 rows with date = invalid-date - Date cannot be parsed.
3. Removed 7 rows with missing unit_price - Revenue cannot be calculated without price. I did NOT guess prices.
4. Standardised category - home, home with space, electronics -> Home, Electronics, Office, Accessories.

## Result
- Starting rows: 525
- Final clean rows: 483
- Unique order_id: 483
- Invalid dates: 0
- Missing unit_price: 0

## Files
- retail-sales-clean.csv - Cleaned dataset
- clean.py - Python code used for cleaning
- retail-sales-raw.csv - Original file