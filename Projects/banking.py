class Bank:
    def _init_(self):
        self.accounts = {}

    def create_account(self, name):
        if name in self.accounts:
            print("Account already exists.")
        else:
            self.accounts[name] = 0
            print(f"Account created for {name}.")

    def deposit(self, name, amount):
        if name in self.accounts:
            self.accounts[name] += amount
            print(f"{amount} deposited to {name}'s account.")
        else:
            print("Account not found.")

    def withdraw(self, name, amount):
        if name in self.accounts and self.accounts[name] >= amount:
            self.accounts[name] -= amount
            print(f"{amount} withdrawn from {name}'s account.")
        else:
            print("Insufficient balance or account not found.")

    def transfer(self, from_acc, to_acc, amount):
        if from_acc in self.accounts and to_acc in self.accounts and self.accounts[from_acc] >= amount:
            self.accounts[from_acc] -= amount
            self.accounts[to_acc] += amount
            print(f"{amount} transferred from {from_acc} to {to_acc}.")
        else:
            print("Transfer failed.")

    def view_balances(self):
        for name, balance in self.accounts.items():
            print(f"{name}: ₹{balance}")


# Sample usage
bank = Bank()
bank.create_account("Alice")
bank.deposit("Alice", 5000)
bank.create_account("Bob")
bank.transfer("Alice", "Bob", 1000)
bank.view_balances()