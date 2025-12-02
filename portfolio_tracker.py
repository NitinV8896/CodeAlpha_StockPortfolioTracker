#portfolio tracker
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "META": 290
}

print("📈 Simple Stock Portfolio Tracker")
print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

portfolio = {}
total_value = 0

while True:
    stock_name = input("\nEnter stock name (or type 'exit' to finish): ").upper()

    if stock_name == "EXIT":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not available. Choose from the list.")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    total_value += stock_prices[stock_name] * quantity

print("\n🧾 Your Portfolio Summary:")
for stock, qty in portfolio.items():
    print(f"{stock} → {qty} shares → Value = ${stock_prices[stock] * qty}")

print("\n💰 Total Investment:", total_value)

# Optional: Save to file
save = input("\nDo you want to save summary to a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio_summary.txt", "w") as file:
        file.write("Portfolio Summary:\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty} shares → ${stock_prices[stock] * qty}\n")
        file.write(f"\nTotal Investment = ${total_value}\n")

    print("📄 File saved as portfolio_summary.txt")
