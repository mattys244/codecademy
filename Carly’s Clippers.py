hairstyles = ["bouffant", "pixie", "dreadlocks", "crew", "bowl", "bob", "mohawk", "flattop"]
prices = [30, 25, 40, 20, 20, 35, 50, 35]
last_week = [2, 3, 5, 8, 4, 4, 6, 2]

total_price = sum(prices)
average_price = total_price / len(prices)
print(f"Average Haircut Price: {average_price}")

new_prices = [p - 5 for p in prices]
print(new_prices)

total_revenue = sum(p * lw for p, lw in zip(prices, last_week))
print(f"Total Revenue: {total_revenue}")

average_daily_revenue = total_revenue / 7

cuts_under_30 = [style for style, price in zip(hairstyles, new_prices) if price < 30]
print(cuts_under_30)
