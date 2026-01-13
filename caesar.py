def encrypt(p, k):
    c = ""
    for char in p:
        code = ord(char)
        if 32<= code <=126:
            c += chr(((code - 32 + k) % 95) + 32)
        else:
            c += char
    return c

def decrypt(c, k):
    p= ""
    for char in c:
        code = ord(char)
        if 32<= code <=126:
            p += chr(((code - 32 - k) % 95) + 32)
        else:
            p += char
    return p
if __name__ == "__main__":
    mode = input("Enter mode (e for encrypt, d for decrypt): ").lower()
    if mode == 'e':
        p = input("Enter the plain text: ")
        k = int(input("Enter the key (shift value): "))
        cipher_text = encrypt(p, k)
        print("Cipher Text:", cipher_text)
    elif mode == 'd':
        c = input("Enter the cipher text: ")
        k = int(input("Enter the key (shift value): "))
        plain_text = decrypt(c, k)
        print("Plain Text:", plain_text)
    else:
        print("Invalid mode selected. Please choose 'e' for encrypt or 'd' for decrypt.") 