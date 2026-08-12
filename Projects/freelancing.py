clients = []
freelancers = []
projects = []

def register_client(name):
    clients.append(name)
    print(f"Client '{name}' registered.")

def register_freelancer(name):
    freelancers.append(name)
    print(f"Freelancer '{name}' registered.")

def assign_project(client, freelancer, title, amount):
    projects.append({'client': client, 'freelancer': freelancer, 'title': title, 'amount': amount, 'status': 'assigned'})
    print(f"Project '{title}' assigned to {freelancer}.")

def complete_project(title):
    for p in projects:
        if p['title'] == title:
            p['status'] = 'completed'
            print(f"Project '{title}' completed. ₹{p['amount']} paid to {p['freelancer']}.")

# Example usage
register_client("Amazon")
register_freelancer("Ankit")
assign_project("Amazon", "Ankit", "App Development", 20000)
complete_project("App Development")
