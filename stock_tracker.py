stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150
}

print("Available Stocks:")
print("AAPL = $180")
print("TSLA = $250")
print("GOOGLE = $150")

stock_name = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

if stock_name in stocks:
    total = stocks[stock_name] * quantity
    print("Total Investment Value: $", total)

    file = open("portfolio.txt", "w")
    file.write(f"Stock: {stock_name}\n")
    file.write(f"Quantity: {quantity}\n")
    file.write(f"Total Value: ${total}\n")
    file.close()

    print("Portfolio saved in portfolio.txt")

else:
    print("Stock not found!")