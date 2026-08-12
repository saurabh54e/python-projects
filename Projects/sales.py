import re
from collections import defaultdict

def parse_transactions(file_path):
    revenue = 0
    seen_ids = set()
    income_by_product = defaultdict(float)

    with open(file_path, "r") as f, open("error_log.txt", "w") as error_log:
        for line in f:
            try:
                # Example format: TX12345|2025-05-01|Mobile|29999.99
                parts = line.strip().split('|')
                if len(parts) != 4:
                    raise ValueError("Incorrect format (missing fields)")

                tx_id, date, product, amount = parts
                if tx_id in seen_ids:
                    raise ValueError("Duplicate transaction ID")

                if not re.match(r"^TX\d{5}$", tx_id):
                    raise ValueError("Invalid transaction ID format")

                amount = float(amount)
                seen_ids.add(tx_id)
                revenue += amount
                income_by_product[product] += amount

            except Exception as e:
                error_log.write(f"Malformed entry: {line.strip()} - Error: {str(e)}\n")

    return revenue, income_by_product

def main():
    file_path = "sales_ledger.txt"
    total_revenue, product_wise = parse_transactions(file_path)
    print("=== Sales Summary ===")
    print(f"Total Revenue: ₹{total_revenue:.2f}")
    print("\nIncome by Product:")
    for product, amount in product_wise.items():
        print(f"- {product}: ₹{amount:.2f}")

if __name__ == "__main__":
    main()
