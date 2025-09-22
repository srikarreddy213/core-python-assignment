def add_to_menu(menu, item):
    menu.append(item)
    return menu

def remove_from_menu(menu, item):
    if item in menu:
        menu.remove(item)
    return menu

def check_in_menu(menu, item):
    if item in menu:
        return item + " is available"
    else:
        return item + " is not available"

initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]

add_item = "Tacos"
remove_item = "Salad"
check_item = "Pizza"

updated_menu = add_to_menu(initial_menu, add_item)
updated_menu = remove_from_menu(updated_menu, remove_item)
availability = check_in_menu(updated_menu, check_item)

print("Updated menu:", updated_menu)
print("Availability:", availability)
