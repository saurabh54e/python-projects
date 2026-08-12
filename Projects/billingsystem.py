products = {
    "apple": 120,
    "banana": 80,
    "milk": 60,
    "bread": 40,
    "eggs": 160,
    "Bread Jam": 25,
    "butter": 20,
    "Condom": 40
}

cart = []

def scan_product():
    item = input("Product: ").lower()
    qty = int(input("Quantity: "))
    if item in products:
        price = products[item] * qty
        cart.append({"item": item, "qty": qty, "total": price})
    else:
        print("Product not found.")

def apply_discount(bill):
    discount = 0
    if bill > 500:
        discount = bill * 0.3  # 30% discount
    return bill - discount

def generate_bill():
    total = sum(item["total"] for item in cart)
    final = apply_discount(total)
    print("\n----- BILL -----")
    for item in cart:
        print(f"{item['item']} x {item['qty']} = ₹{item['total']}")
    print(f"Total: ₹{total}")
    print(f"Final after discount: ₹{final}")

while True:
    print("\n1. Scan Product\n2. Generate Bill\n3. Exit")
    ch = input("Enter choice: ")
    if ch == '1':
        scan_product()
    elif ch == '2':
        generate_bill()
        cart.clear()
    elif ch == '3':
        break
