# Simple Stock Price Tracker
# B.Tech Student Level Project

stocks = {
    "TCS": 3500,
    "INFY": 1450,
    "WIPRO": 420,
    "RELIANCE": 2800,
    "HDFC": 1650
}

print("📈 Welcome to Stock Price Tracker")

total_value = 0

while True:
    stock_name = input("\nEnter Stock Name (or type EXIT to stop): ").upper()

    if stock_name == "EXIT":
        break

    if stock_name in stocks:

        quantity = int(input("Enter Quantity: "))

        stock_price = stocks[stock_name]

        investment = stock_price * quantity

        total_value += investment

        print("\n✅ Stock:", stock_name)
        print("💰 Price per Share:", stock_price)
        print("📦 Quantity:", quantity)
        print("📊 Total Investment:", investment)

    else:
        print("❌ Stock not found!")

print("\n==============================")
print("📈 Total Portfolio Value:", total_value)
print("==============================")
print("🙏 Thank You for Using Stock Tracker")