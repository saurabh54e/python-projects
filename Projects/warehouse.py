inventory = {}

def add_item(name, quantity):
    inventory[name] = inventory.get(name, 0) + quantity
    print(f"{quantity} {name}(s) added.")

def remove_item(name, quantity):
    if name in inventory and inventory[name] >= quantity:
        inventory[name] -= quantity
        print(f"{quantity} {name}(s) removed.")
    else:
        print("Insufficient stock or item not found.")

def generate_report():
    print("Current Inventory Report:")
    for item, qty in inventory.items():
        print(f"{item}: {qty}")

# Example 
add_item("Remote", 30)
remove_item("Remote", 5)
generate_report()

add_item("Russian Bicuit", 60)
remove_item("Russian Biscuit", 20)
add_item("5-star", 32)
remove_item("5-star", 2)
generate_report()

add_item("Iris", 26)
remove_item("Iris", 6)
generate_report()
