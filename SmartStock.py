"""
SmartStock - Advanced Stock Portfolio Tracker
CodeAlpha Python Programming Internship - Task 2

Uses predefined sample prices. It does not fetch live market data.
"""

import csv
from datetime import datetime
from pathlib import Path

STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "MSFT": 400.00,
    "GOOGL": 150.00,
    "AMZN": 170.00,
}

REPORT_FILE = Path("SmartStock_Report.csv")


def display_available_stocks():
    print("\nAVAILABLE STOCKS (sample prices)")
    print("-" * 38)
    print(f"{'SYMBOL':<12}{'PRICE':>15}")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<12}${price:>14.2f}")
    print("-" * 38)


def get_positive_quantity():
    try:
        quantity = int(input("Enter quantity: ").strip())
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return None
        return quantity
    except ValueError:
        print("Invalid quantity. Enter a whole number, such as 5.")
        return None


def add_stock(portfolio):
    display_available_stocks()
    symbol = input("Enter stock symbol: ").strip().upper()

    if symbol not in STOCK_PRICES:
        print("Unknown stock symbol. Choose one from the list.")
        return

    quantity = get_positive_quantity()
    if quantity is None:
        return

    portfolio[symbol] = portfolio.get(symbol, 0) + quantity
    print(f"Added {quantity} share(s) of {symbol}.")
    print(f"Your total {symbol} quantity is now {portfolio[symbol]}.")


def calculate_total(portfolio):
    return sum(STOCK_PRICES[symbol] * quantity
               for symbol, quantity in portfolio.items())


def view_portfolio(portfolio):
    if not portfolio:
        print("\nYour portfolio is empty. Add a stock first.")
        return

    print("\nSMARTSTOCK PORTFOLIO")
    print("=" * 66)
    print(f"{'SYMBOL':<12}{'QUANTITY':>10}{'PRICE':>16}{'INVESTMENT':>20}")
    print("-" * 66)

    for symbol in sorted(portfolio):
        quantity = portfolio[symbol]
        price = STOCK_PRICES[symbol]
        investment = quantity * price
        print(f"{symbol:<12}{quantity:>10}${price:>15,.2f}${investment:>19,.2f}")

    print("-" * 66)
    print(f"{'TOTAL PORTFOLIO VALUE':<38}${calculate_total(portfolio):>27,.2f}")
    print("=" * 66)


def remove_stock(portfolio):
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    print("Current holdings:", ", ".join(sorted(portfolio)))
    symbol = input("Enter the symbol to remove: ").strip().upper()

    if symbol not in portfolio:
        print("That stock is not in your portfolio.")
        return

    quantity = portfolio.pop(symbol)
    print(f"Removed {quantity} share(s) of {symbol}.")


def export_portfolio(portfolio):
    if not portfolio:
        print("\nNothing to export. Your portfolio is empty.")
        return

    try:
        with REPORT_FILE.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["Stock Symbol", "Quantity", "Sample Price",
                             "Total Investment"])

            for symbol in sorted(portfolio):
                quantity = portfolio[symbol]
                price = STOCK_PRICES[symbol]
                writer.writerow([symbol, quantity, f"{price:.2f}",
                                 f"{quantity * price:.2f}"])

            writer.writerow([])
            writer.writerow(["", "", "Total Portfolio Value",
                             f"{calculate_total(portfolio):.2f}"])
            writer.writerow(["Generated At",
                             datetime.now().isoformat(timespec="seconds")])

        print(f"CSV report saved as: {REPORT_FILE.resolve()}")
    except OSError as error:
        print(f"Could not save the CSV report: {error}")


def show_menu():
    print("\n" + "=" * 42)
    print("          SMARTSTOCK TRACKER")
    print("=" * 42)
    print("1. Add stock")
    print("2. View portfolio")
    print("3. Remove stock")
    print("4. View available stocks")
    print("5. Export portfolio to CSV")
    print("6. Exit")
    print("=" * 42)


def main():
    portfolio = {}
    print("Welcome to SmartStock!")
    print("Prices are fixed sample values, not live market quotes.")

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_stock(portfolio)
        elif choice == "2":
            view_portfolio(portfolio)
        elif choice == "3":
            remove_stock(portfolio)
        elif choice == "4":
            display_available_stocks()
        elif choice == "5":
            export_portfolio(portfolio)
        elif choice == "6":
            print("\nThank you for using SmartStock. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
