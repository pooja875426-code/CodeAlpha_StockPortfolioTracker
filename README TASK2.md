# SmartStock – Advanced Stock Portfolio Tracker

**CodeAlpha Python Programming Internship – Task 2**

SmartStock is a menu-driven Python console application for tracking a small stock portfolio. Users can add stock quantities, view calculated investment values, remove holdings, and export a CSV report.

## Features
- Predefined stock symbols and sample prices
- Add multiple stocks; repeated entries are combined
- Calculate each holding and the total portfolio value
- Validate stock symbols and positive whole-number quantities
- Remove a stock holding
- Export holdings to `SmartStock_Report.csv`
- Menu-driven interface

## Requirements
- Python 3.8 or later
- No third-party packages required

## Run
1. Open this folder in a terminal.
2. Run `python SmartStock.py`.
3. In Python IDLE, open `SmartStock.py` and press F5.

## Sample stock prices
| Symbol | Company | Sample price |
|---|---|---:|
| AAPL | Apple | $180.00 |
| TSLA | Tesla | $250.00 |
| MSFT | Microsoft | $400.00 |
| GOOGL | Alphabet | $150.00 |
| AMZN | Amazon | $170.00 |

These are fixed demonstration values, not live market prices. They are not suitable for real investment decisions.

## Example
- AAPL: 5 × $180 = $900
- TSLA: 3 × $250 = $750
- Total: $1,650

## Menu
1. Add stock
2. View portfolio
3. Remove stock
4. View available stocks
5. Export portfolio to CSV
6. Exit

## CSV export
Choose option 5. `SmartStock_Report.csv` is created in the program's current working directory and can be opened in Excel.

## Python concepts
Dictionaries, functions, loops, conditionals, input/output, arithmetic, exception handling, file handling, and the `csv` module.

## Limitation
Holdings are stored in memory while the program runs. Export the CSV before exiting to keep a copy. Prices are predefined and not updated from a live market feed.
