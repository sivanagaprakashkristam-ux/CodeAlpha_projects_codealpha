#Stock price 
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400,
    "AMZN": 190
}

portfolio = {}

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stock_prices:
        portfolio[name] = quantity
    else:
        print("Stock not available")

total = 0

print("\nStock Portfolio")

for name, quantity in portfolio.items():
    price = stock_prices[name]
    value = price * quantity

    print(name, price, quantity, value)

    total += value

print("Total Investment:", total)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio\n")

    for name, quantity in portfolio.items():
        value = stock_prices[name] * quantity
        file.write(f"{name} - Quantity: {quantity}, Value: {value}\n")

    file.write(f"Total Investment: {total}")

print("File saved successfully")