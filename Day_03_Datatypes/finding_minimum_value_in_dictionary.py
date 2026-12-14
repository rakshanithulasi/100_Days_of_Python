product_prices = {
    'Headphones': 1800,
    'Mouse': 750,
    'Monitor': 12500,
    'Speaker': 2200,
    'Webcam': 1500
}

min_value = list(product_prices.values())[0]
for i in product_prices.values():
    if i < min_value:
        min_value = i
    
print(min_value)