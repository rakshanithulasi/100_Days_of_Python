orders = {
    301: 'Pending',
    302: 'Completed',
    303: 'Shipped',
    304: 'Cancelled',
    305: 'Processing'
}

value = 303
search = False
for i in orders.keys():
    if i == value:
        search = True
print(search)