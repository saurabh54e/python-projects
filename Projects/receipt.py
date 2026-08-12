items = []
while True:
    item = input("Enter item name (or 'done' to finish): ")
    if item.lower() == 'done':
        break
    price = float(input("Enter item price: ₹"))
    qty = int(input("Enter quantity: "))
    items.append((item, price, qty))

print("\n--------- RECEIPT ---------")
print(f"{'Item':15}{'Qty':>5}{'Price':>10}{'Total':>10}")
total = 0
for name, price, qty in items:
    line_total = price * qty
    total += line_total
    print(f"{name:15}{qty:>5}{price:>10.2f}{line_total:>10.2f}")

tax = total * 0.18
grand_total = total + tax
print(f"\n{'Subtotal':30}{total:>10.2f}")
print(f"{'Tax (18%)':30}{tax:>10.2f}")
print(f"{'Grand Total':30}{grand_total:>10.2f}")
print("----------------------------")