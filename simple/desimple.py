from simplecrypt import decrypt

password = "Password123"

with open("encrypted_message.bin", "rb") as f:
    encrypted = f.read()    

decrypted = decrypt(password, encrypted)

print("Decrypted message:", decrypted.decode())