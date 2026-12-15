student_marks = {
    'Arun': 85,
    'Priya': 92,
    'Karthik': 78,
    'Divya': 95,
    'Meena': 80
}

total = 0
for i in student_marks.values():
    total = total + i
avg = total / len(student_marks)
print(avg)