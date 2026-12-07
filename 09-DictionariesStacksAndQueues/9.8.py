price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}

print("Prices before discount:")
for item, price in price_list.items():
    print(item, price)
total_before = round(sum(price_list.values()), 2)
print("Total before discount:", total_before)
for item in price_list:
    price_list[item] = round(price_list[item] * 0.90, 2)
print("Prices after the discount:")
for item, price in price_list.items():
    print(item, price)
total_after = round(sum(price_list.values()), 2)
print("Total after discount:", total_after)
