products = {
    201: 'Laptop',
    202: 'Mobile',
    203: 'Tablet',
    204: 'Keyboard'
}

search = 'Mobile'

for i in products.values():
    if i == search:
        print(i)