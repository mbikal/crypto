from cryptography.fernet import Fernet

key = Fernet.generate_key()
fernet = Fernet(key)

with open("fernetkey.key", "wb") as key_file:
    key_file.write(key) 

with open("data.txt", "rb") as file:
    original = file.read()

encrypted = fernet.encrypt(original)

with open("encrypted_data.bin", "wb") as encrypted_file:
    encrypted_file.write(encrypted)
print("Encrypted data:", encrypted)

