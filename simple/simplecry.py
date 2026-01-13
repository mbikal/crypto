from simplecrypt import encrypt

password = "Password123"

with open("message.txt", "rb") as f:
    message = f.read()

encrypted = encrypt(password, message)

with open("encrypted_message.bin", "wb") as f:
    f.write(encrypted)

print("Encrypted message written to 'encrypted_message.txt'")