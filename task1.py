import string
import collections

# Common English letters for frequency substitution
english_common = ['E', 'T', 'A']

# --- Read ciphertext from file ---
with open("ciphertext.txt", "r") as file:
    ciphertext = file.read().strip()
print("Ciphertext:", ciphertext)

# --- Count letter frequency ---
def count_letter_frequency(ciphertext):
    ciphertext = ''.join([c for c in ciphertext if c in string.ascii_letters])
    frequency = collections.Counter(ciphertext.upper())
    full_freq = {letter: frequency.get(letter, 0) for letter in string.ascii_uppercase}
    return full_freq

# --- User substitution (protected letters E, T, A) ---
def user_replace_letter(ciphertext):
    ciphertext = ciphertext.upper()
    protected_letters = ['E', 'T', 'A']
    print(f"current ciphertext: {ciphertext}")
    while True:
        old_letter = input("Enter the letter you want to replace (or 'exit' to finish): ").upper()
        if old_letter == 'EXIT':
            break
        if old_letter in protected_letters:
            print(f"Letter '{old_letter}' is protected and cannot be replaced. Please try again.")
            continue
        if old_letter not in ciphertext:
            print(f"Letter '{old_letter}' not found in the ciphertext. Please try again.")
            continue
        new_letter = input(f"Enter the new letter to replace '{old_letter}': ").upper()
        if len(new_letter) != 1 or new_letter not in string.ascii_letters:
            print("Please enter a single valid letter.")
            continue
        ciphertext = ciphertext.replace(old_letter, new_letter)
    return ciphertext

# --- Atbash cipher mapping ---
def atbash_cipher(text):
    abash = {chr(i): chr(90 - (i - 65)) for i in range(65, 91)}  # A-Z
    abash.update({chr(i): chr(122 - (i - 97)) for i in range(97, 123)})  # a-z
    return ''.join([abash.get(c, c) for c in text])

# --- Ask user if they want Atbash decoding ---
use_atbash = input("Do you want to apply Atbash decryption? (yes/no): ").lower()

if use_atbash == 'yes':
    deciphered_text = atbash_cipher(ciphertext)
else:
    # --- Frequency analysis ---
    freq = count_letter_frequency(ciphertext)
    print("Letter Frequency:", freq)

    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    print("Sorted Frequency:", sorted_freq)

    top_3 = [item for item in sorted_freq if item[1] > 0][:3]
    print("Top 3 Most Frequent Letters:", top_3)

    # --- Automatic mapping of top 3 letters to E, T, A ---
    mapping = {top_3[i][0]: english_common[i] for i in range(len(top_3))}
    deciphered_text = ''.join([mapping.get(c, c) for c in ciphertext])

    # --- Allow user to refine substitutions ---
    deciphered_text = user_replace_letter(deciphered_text)

# --- Save final output ---
output_file = "output.txt"
with open(output_file, "w") as file:
    file.write(deciphered_text)

print(f"Final Deciphered Text written to {output_file}")
