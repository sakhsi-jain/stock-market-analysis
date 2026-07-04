# Stock Market Analysis
# Author: Sakshi Jain
# Tools: Python

# Stock data - last 10 days
stock_data = {
    'Day': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Company': ['TCS'] * 10,
    'Price': [3200, 3250, 3180, 3300, 3350, 3280, 3400, 3450, 3380, 3500],
    'Volume': [100000, 120000, 90000, 150000, 130000, 110000, 160000, 140000, 125000, 170000]
}

print("STOCK MARKET ANALYSIS - TCS")
print("=" * 50)

prices = stock_data['Price']
volumes = stock_data['Volume']
days = stock_data['Day']

# Basic stats
print(f"Opening Price (Day 1): ₹{prices[0]}")
print(f"Closing Price (Day 10): ₹{prices[-1]}")
print(f"Highest Price: ₹{max(prices)}")
print(f"Lowest Price: ₹{min(prices)}")
print(f"Average Price: ₹{sum(prices)/len(prices):.2f}")

# Price change
price_change = prices[-1] - prices[0]
price_change_pct = (price_change / prices[0]) * 100
print(f"\nPrice Change: ₹{price_change}")
print(f"Percentage Change: {price_change_pct:.2f}%")

if price_change > 0:
    print("Trend: BULLISH 📈 (Price Going Up)")
else:
    print("Trend: BEARISH 📉 (Price Going Down)")

# Moving average (5 day)
print("\n5-DAY MOVING AVERAGE")
print("-" * 50)
for i in range(4, len(prices)):
    ma = sum(prices[i-4:i+1]) / 5
    print(f"Day {i+1}: ₹{ma:.2f}")

# Volume analysis
print("\nVOLUME ANALYSIS")
print("-" * 50)
avg_volume = sum(volumes) / len(volumes)
print(f"Average Daily Volume: {avg_volume:,.0f}")
print(f"Highest Volume Day: Day {volumes.index(max(volumes))+1} ({max(volumes):,} shares)")
print(f"Lowest Volume Day: Day {volumes.index(min(volumes))+1} ({min(volumes):,} shares)")

# Daily returns
print("\nDAILY RETURNS")
print("-" * 50)
for i in range(1, len(prices)):
    daily_return = ((prices[i] - prices[i-1]) / prices[i-1]) * 100
    direction = "↑" if daily_return > 0 else "↓"
    print(f"Day {i+1}: {direction} {daily_return:.2f}%")

print("\nAnalysis Complete!")
