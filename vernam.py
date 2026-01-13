def vernam_encrypt(plaintext, key):
    # Convert plaintext and key to bytes
    p_bytes = plaintext.encode()
    k_bytes = key.encode()
    
    if len(p_bytes) != len(k_bytes):
        raise ValueError("Key must be the same length as plaintext.")
    
    # XOR each byte
    cipher_bytes = bytes([b ^ k_bytes[i] for i, b in enumerate(p_bytes)])
    
    # Convert ciphertext to hex
    cipher_hex = cipher_bytes.hex()
    return cipher_hex

def vernam_decrypt(cipher_hex, key):
    c_bytes = bytes.fromhex(cipher_hex)
    k_bytes = key.encode()
    
    if len(c_bytes) != len(k_bytes):
        raise ValueError("Key must be the same length as ciphertext.")
    
    # XOR again to get plaintext
    plain_bytes = bytes([b ^ k_bytes[i] for i, b in enumerate(c_bytes)])
    return plain_bytes.decode()

if __name__ == "__main__":
    mode = input("Enter mode (e for encrypt, d for decrypt): ").lower()
    
    if mode == "e":
        plaintext = input("Enter plaintext: ")
        key = input("Enter key (same length as plaintext): ")
        cipher = vernam_encrypt(plaintext, key)
        print("Ciphertext (hex):", cipher)
    
    elif mode == "d":
        cipher_hex = input("Enter ciphertext (hex): ")
        key = input("Enter key (same length as ciphertext): ")
        plain = vernam_decrypt(cipher_hex, key)
        print("Plaintext:", plain)
    
    else:
        print("Invalid mode. Choose 'e' for encrypt or 'd' for decrypt.")
