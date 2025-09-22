


def calculate_total(cart_items):
    count = 0
    total = 0
    for item in cart_items:
        total = total + cart_items[item]
        count = count + 1
    if count > 5:
        discount = total * 10 / 100
        total = total - discount
    return total

cart_items = {'Laptop': 50000, 'Headphones': 2000, 'Mouse': 500, 'Keyboard': 1500}

if len(cart_items) == 0:
    print("Cart is empty")
else:
    total_price = calculate_total(cart_items)
    print("Total Price:", int(total_price))
