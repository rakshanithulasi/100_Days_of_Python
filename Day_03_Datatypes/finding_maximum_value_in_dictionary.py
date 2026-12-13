product_prices = {
    'Laptop': 55000,
    'Mobile': 25000,
    'Tablet': 18000,
    'Monitor': 12000,
    'Keyboard': 2500
}

max = 0
for i in product_prices.values():
    if i > max:
        max = i
print(max)