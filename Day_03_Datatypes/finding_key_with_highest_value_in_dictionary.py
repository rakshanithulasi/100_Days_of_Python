employee_salaries = {
    'Arun': 35000,
    'Priya': 45000,
    'Karthik': 30000,
    'Divya': 55000,
    'Meena': 40000
}


employee_name = list(employee_salaries.keys())[0]
max_salary = employee_salaries[employee_name]

for i in employee_salaries.keys():
    if employee_salaries[i] > max_salary:
        max_salary = employee_salaries[i]
        employee_name = i

print(employee_name)