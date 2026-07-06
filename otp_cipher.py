import random

# Define alphabet (A–Z and space)
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "

# Function to make a random key
def make_key(length):
    key = ""
    for i in range(length):
        key = key + random.choice(ALPHABET)
    return key

# Encrypt function
def Encrypt(plaintext, key):
    ciphertext = ""
    for i in range(len(plaintext)):
        p = ALPHABET.index(plaintext[i])
        k = ALPHABET.index(key[i])
        c = (p + k) % len(ALPHABET)
        ciphertext = ciphertext + ALPHABET[c]
    return ciphertext

# Decrypt function
def Decrypt(ciphertext, key):
    plaintext = ""
    for i in range(len(ciphertext)):
        c = ALPHABET.index(ciphertext[i])
        k = ALPHABET.index(key[i])
        p = (c - k) % len(ALPHABET)
        plaintext = plaintext + ALPHABET[p]
    return plaintext


print("===Encryption===")
user_input = input("Enter your message (A-Z and spaces only): ").upper()

# Remove any characters not in alphabet
for ch in user_input:
    if ch not in ALPHABET:
        print("Error: Only capital letters A–Z and spaces are allowed.")
        exit()

key = make_key(len(user_input))
ciphertext = Encrypt(user_input, key)
decrypted = Decrypt(ciphertext, key)

print("\nPlaintext :", user_input)
print("Key       :", key)
print("Ciphertext:", ciphertext)
print("Decrypted :", decrypted)
