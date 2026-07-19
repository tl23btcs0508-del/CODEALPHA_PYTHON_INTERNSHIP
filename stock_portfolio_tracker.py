# CodeAlpha Internship - Task 2
# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 150
}

portfolio = {}
total_investment = 0

print("=" * 40)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 40)

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : Rs.{price}")

print("\nEnter 'DONE' when you are finished.\n")

# Taking user input
while True:
    stock_name = input("Enter Stock Name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Please try again.\n")
        continue

    try:
        quantity = int(input("Enter Quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than 0.\n")
            continue
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    if stock_name in portfolio:
        portfolio[stock_name] += quantity
    else:
        portfolio[stock_name] = quantity

print("\n")
print("=" * 40)
print("PORTFOLIO SUMMARY")
print("=" * 40)

output = []

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_investment += investment

    line = f"{stock} - {quantity} shares x Rs.{stock_prices[stock]} = Rs.{investment}"
    print(line)
    output.append(line)

print("-" * 40)
print(f"Total Investment Value = Rs.{total_investment}")

output.append("-" * 40)
output.append(f"Total Investment Value = Rs.{total_investment}")

# Save result to a text file
with open("portfolio.txt", "w", encoding="utf-8") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=" * 40 + "\n")
    for line in output:
        file.write(line + "\n")

print("\nPortfolio has been saved successfully to 'portfolio.txt'")