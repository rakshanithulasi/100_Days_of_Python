product_prices = {
    'Laptop': 55000,
    'Mouse': 750,
    'Monitor': 12500,
    'Keyboard': 2500,
    'Webcam': 1500
}

products_price = list(product_prices.keys())[0]
min_salary = list(product_prices.values())[0]

for i in product_prices:
    if product_prices[i] < min_salary:
        min_salary = product_prices[i]
        products_price = i
print(products_price)