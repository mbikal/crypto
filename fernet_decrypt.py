from cryptography.fernet import Fernet

with open("fernetkey.key", "rb") as key_file:
    key = key_file.read()

fernet = Fernet(key)

with open("encrypted_data.bin", "rb") as encrypted_file:
    encrypted = encrypted_file.read()

decrypted = fernet.decrypt(encrypted)

print("Decrypted data:", decrypted.decode())