"""
Stock Portfolio Tracker
A beginner-friendly Python project using dictionary, input/output,
basic arithmetic, and optional CSV/TXT file handling.
"""

import csv

# Hardcoded stock prices (sample prices, not live market prices)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 185,
    "NVDA": 130,
}


def show_stock_prices():
    print("\nAvailable stocks and sample prices:")
    print("-" * 35)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:8} : ${price:.2f}")
    print("-" * 35)


def get_portfolio():
    portfolio = {}

    while True:
        symbol = input("\nEnter stock symbol (or type DONE to finish): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print("Stock not found. Please choose a symbol from the list.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {symbol}: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue
        except ValueError:
            print("Please enter a whole number for quantity.")
            continue

        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.")

    return portfolio


def calculate_total(portfolio):
    total = 0
    rows = []

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        investment = price * quantity
        total += investment
        rows.append((symbol, quantity, price, investment))

    return total, rows


def display_portfolio(rows, total):
    print("\n" + "=" * 55)
    print("                 STOCK PORTFOLIO")
    print("=" * 55)
    print(f"{'STOCK':<10}{'QUANTITY':>10}{'PRICE':>15}{'VALUE':>15}")
    print("-" * 55)

    for symbol, quantity, price, investment in rows:
        print(f"{symbol:<10}{quantity:>10}{price:>15.2f}{investment:>15.2f}")

    print("-" * 55)
    print(f"{'TOTAL INVESTMENT':<35}{total:>20.2f}")
    print("=" * 55)


def save_as_csv(rows, total):
    filename = "portfolio.csv"
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Investment Value"])
        writer.writerows(rows)
        writer.writerow([])
        writer.writerow(["TOTAL", "", "", total])
    print(f"Portfolio saved to {filename}")


def save_as_txt(rows, total):
    filename = "portfolio.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write("STOCK PORTFOLIO TRACKER\n")
        file.write("=" * 45 + "\n")
        for symbol, quantity, price, investment in rows:
            file.write(
                f"{symbol}: {quantity} shares x ${price:.2f} = ${investment:.2f}\n"
            )
        file.write("-" * 45 + "\n")
        file.write(f"TOTAL INVESTMENT: ${total:.2f}\n")
    print(f"Portfolio saved to {filename}")


def main():
    print("=" * 45)
    print("          STOCK PORTFOLIO TRACKER")
    print("=" * 45)
    print("Note: Prices are sample hardcoded values, not live market data.")

    show_stock_prices()
    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks were entered. Exiting.")
        return

    total, rows = calculate_total(portfolio)
    display_portfolio(rows, total)

    choice = input("\nSave result? (csv/txt/no): ").strip().lower()
    if choice == "csv":
        save_as_csv(rows, total)
    elif choice == "txt":
        save_as_txt(rows, total)
    else:
        print("Result was not saved.")

    print("\nThank you for using Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
