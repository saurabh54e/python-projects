from cryptography.fernet import Fernet

# Generate and save this key once
key = Fernet.generate_key()
fernet = Fernet(key)

passwords = {}

def add_password(site, username, password):
    encrypted = fernet.encrypt(password.encode())
    passwords[site] = {'username': username, 'password': encrypted}
    print("Password added.")

def retrieve_password(site):
    if site in passwords:
        decrypted = fernet.decrypt(passwords[site]['password']).decode()
        print(f"Username: {passwords[site]['username']}, Password: {decrypted}")
    else:
        print("Site not found.")

# Example usage
add_password("gmail.com", "saurabh", "mypassword123")
retrieve_password("gmail.com")
