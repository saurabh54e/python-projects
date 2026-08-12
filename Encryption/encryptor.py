import Encryption.encrypt_decrypt_module as encrypt_decrypt_module

def encrypt_file(input_file, output_binary_file):
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Shift each character by 3
        encrypted = ''.join([chr((ord(c) + 3) % 256) for c in content])
        
        # Write to binary file
        with open(output_binary_file, 'wb') as f:
            f.write(encrypted.encode('utf-8'))

        print("Encryption complete. Data saved to binary file.")
    except Exception as e:
        print(f"Error: {e}")

def decrypt_file(input_binary_file, output_text_file):
    try:
        decrypted = encrypt_decrypt_module.decrypt(input_binary_file)
        with open(output_text_file, 'w', encoding='utf-8') as f:
            f.write(decrypted)
        print("Decryption complete. Output written to:", output_text_file)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    encrypt_file("input.txt", "encrypted_data.bin")
    decrypt_file("encrypted_data.bin", "decrypted_output.txt")
