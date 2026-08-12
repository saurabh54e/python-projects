customers = []

def add_customer(name, email, phone):
    customers.append({'name': name, 'email': email, 'phone': phone, 'interactions': []})
    print(f"Customer '{name}' added.")

def log_interaction(name, note):
    for c in customers:
        if c['name'] == name:
            c['interactions'].append(note)
            print(f"Interaction logged for {name}.")
            return
    print("Customer not found.")

def show_customers():
    for c in customers:
        print(f"{c['name']} | {c['email']} | {c['phone']} | Notes: {c['interactions']}")

# Example usage
add_customer("Saurabh", "Saurabhsingh505152@gmail.com", "7739390384")
log_interaction("Saurabh", "Called about new offer.")
show_customers()

add_customer("Rajkaran", "Rajkaransingh22@gmail.com", "7527852034")
log_interaction("Rajkaran", "Informed him about new discount")
show_customers()