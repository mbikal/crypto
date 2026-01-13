def vigenere_encrypt(plaintext, keyword):
    plaintext = plaintext.upper()
    keyword = keyword.upper()
    cipher = ""
    
    for i, char in enumerate(plaintext):
        if char.isalpha():
            P = ord(char) - ord('A')                      # Convert letter to number 0-25
            K = ord(keyword[i % len(keyword)]) - ord('A') # Key letter number, repeat keyword
            C = (P + K) % 26                              # Encryption formula
            cipher += chr(C + ord('A'))                   # Convert back to letter
        else:
            cipher += char  # Keep non-letter characters unchanged
    return cipher

def vigenere_decrypt(ciphertext, keyword):
    ciphertext = ciphertext.upper()
    keyword = keyword.upper()
    plaintext = ""
    
    for i, char in enumerate(ciphertext):
        if char.isalpha():
            C = ord(char) - ord('A')                      # Cipher number
            K = ord(keyword[i % len(keyword)]) - ord('A') # Key number
            P = (C - K) % 26                              # Decryption formula
            plaintext += chr(P + ord('A'))                # Convert back to letter
        else:
            plaintext += char
    return plaintext

if __name__ == "__main__":
    mode = input("Enter mode (e for encrypt, d for decrypt): ").lower()
    
    if mode == "e":
        plaintext = input("Enter plaintext: ")
        keyword = input("Enter keyword: ")
        cipher = vigenere_encrypt(plaintext, keyword)
        print("Ciphertext:", cipher)
        
    elif mode == "d":
        ciphertext = input("Enter ciphertext: ")
        keyword = input("Enter keyword: ")
        plain = vigenere_decrypt(ciphertext, keyword)
        print("Plaintext:", plain)
        
    else:
        print("Invalid mode. Choose 'e' for encrypt or 'd' for decrypt.")
