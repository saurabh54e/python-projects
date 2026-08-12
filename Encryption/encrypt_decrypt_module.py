# encrypt_decrypt_module.py

def decrypt(binary_file_path):
    try:
        with open(binary_file_path, 'rb') as f:
            encrypted_data = f.read()

        encrypted_text = encrypted_data.decode('utf-8')
        
        # Reverse the shift (subtract 3)
        decrypted = ''.join([chr((ord(c) - 3) % 256) for c in encrypted_text])
        
        return decrypted
    except Exception as e:
        print(f"Decryption error: {e}")
        return ""
