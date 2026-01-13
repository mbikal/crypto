import numpy as np

def hill_encrypt(plaintext, key_matrix):
    plaintext = plaintext.upper().replace(" ", "")
    ciphertext = ""
    
    # Convert letters to numbers
    nums = [ord(c) - ord('A') for c in plaintext]
    
    # Pad plaintext if length is not divisible by key size
    n = key_matrix.shape[0]
    if len(nums) % n != 0:
        nums += [23] * (n - len(nums) % n)  # pad with 'X' → 23
    
    # Encrypt in blocks
    for i in range(0, len(nums), n):
        block = np.array(nums[i:i+n])
        cipher_block = key_matrix.dot(block) % 26
        ciphertext += ''.join([chr(c + ord('A')) for c in cipher_block])
    
    return ciphertext

if __name__ == "__main__":
    key_matrix = np.array([[3, 3],
                           [2, 5]])
    
    plaintext = input("Enter plaintext (2-letter blocks): ")
    ciphertext = hill_encrypt(plaintext, key_matrix)
    print("Ciphertext:", ciphertext)
