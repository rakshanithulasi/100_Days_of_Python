daily_sales = [4500, 8200, 3100, 9500, 6700, 5200]
max_Sales = daily_sales[0]

for i in daily_sales:
    if i > max_Sales:
        max_Sales = i
print(max_Sales)