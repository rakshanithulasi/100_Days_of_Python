monthly_expenses = {
    'Food': 4500,
    'Travel': 2000,
    'Shopping': 3500,
    'Electricity': 1500,
    'Internet': 800
}

sum = 0
for i in monthly_expenses.values():
    sum = sum + i
print(sum)
