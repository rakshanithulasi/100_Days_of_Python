product_prices = {
    'Laptop': 55000,
    'Mobile': 25000,
    'Tablet': 18000,
    'Monitor': 12000,
    'Keyboard': 2500
}

max_value = 0
for i in product_prices.values():
    if i > max_value:
        max_value = i
print(max_value)
