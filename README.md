# Stock Portfolio Tracker

A beginner-friendly Python command-line project that calculates the total value
of a stock portfolio using manually entered quantities and hardcoded sample prices.

## Features
- Shows a dictionary of stock symbols and sample prices.
- Accepts stock symbols and share quantities from the user.
- Calculates each stock's investment value and the total portfolio value.
- Optionally saves the result as `portfolio.csv` or `portfolio.txt`.
- Uses only Python's standard library (no external packages required).

## Sample stock prices
These are example values for this project, not live market prices:
- AAPL: $180
- TSLA: $250
- GOOGL: $140
- MSFT: $420
- AMZN: $185
- NVDA: $130

## Requirements
- Python 3.8 or newer

## How to run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

4. Enter stock symbols and quantities.
5. Type `DONE` when finished.
6. Choose `csv`, `txt`, or `no` to save the result.

## Example
If you enter:
- AAPL quantity: 2
- TSLA quantity: 3

The total is:
- AAPL: 2 × $180 = $360
- TSLA: 3 × $250 = $750
- Total investment = $1,110

## Concepts used
- Dictionary
- `input()` and `print()`
- Loops and conditional statements
- Functions
- Basic arithmetic
- File handling with CSV and TXT

## Note
This is an educational tracker. It does not fetch live stock prices and is not
investment advice.
