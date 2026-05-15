stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330
}

total = 0

print("Stock Portfolio Tracker")

for stock, price in stocks.items():
    quantity = int(input(f"Enter quantity for {stock}: "))
    total += price * quantity

print("Total Investment Value: $", total)