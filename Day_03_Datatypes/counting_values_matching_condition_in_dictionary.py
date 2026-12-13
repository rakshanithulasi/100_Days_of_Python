products = {
    401 : 'Laptop',
    402 : 'Mobile',
    403 : 'Laptop',
    404 : 'Phone', 
    405 : 'Laptop',
    406 : 'Keyboard'
}

search = 'Laptop'
count = 0
for i in products.values():
    if i == search:
        count = count + 1
print(count)