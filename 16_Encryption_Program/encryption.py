# Bro Code Python Full Course — Project: Encryption Program
import random
import string

# 1. Gather all printable characters (letters, numbers, punctuation, spaces)
chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)

# Copy the character list and shuffle it to create a secret static encryption key
key = chars.copy()
random.seed(42)  # Locking the random seed ensures the key shuffles identically every run!
random.shuffle(key)

# 2. ENCRYPTION PROCESS
print("--- Python Encryption Engine (Substitution Cipher) ---")
plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    if letter in chars:
        index = chars.index(letter)
        cipher_text += key[index]
    else:
        cipher_text += letter

print(f"\nOriginal Message:  {plain_text}")
print(f"Encrypted Cipher:  {cipher_text}")

# 3. DECRYPTION PROCESS
print("\n--- Decryption Process Commencing ---")
cipher_input = input("Enter the cipher text to decode: ")
decoded_text = ""

for letter in cipher_input:
    if letter in key:
        index = key.index(letter)
        decoded_text += chars[index]
    else:
        decoded_text += letter

print(f"Decoded Message:   {decoded_text}")