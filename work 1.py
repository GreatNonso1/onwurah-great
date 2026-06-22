# assigment no 1
# topic: advanced name cliper system
def encrypt_name(full_name, key):
    encrypted = ""

    for char in full_name:
        if char.isalpha():
            if char.isupper():
                encrypted += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
            elif char.islower():
                encrypted += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        else:
            encrypted += char

    if key % 2 == 0:
        encrypted = encrypted[::-1]

    return encrypted


def decrypt_name(encrypted_text, key):
    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]

    decrypted = ""

    for char in encrypted_text:
        if char.isalpha():
            if char.isupper():
                decrypted += chr((ord(char) - ord('A') - key) % 26 + ord('A'))
            elif char.islower():
                decrypted += chr((ord(char) - ord('a') - key) % 26 + ord('a'))
        else:
            decrypted += char

    return decrypted


# Main Program
full_name = "Onwurah Great Chinonso"
key = len(full_name.split()[0])
  
# Length of first name
encrypted = encrypt_name(full_name, key)
decrypted = decrypt_name(encrypted, key)

print("Original Name :", full_name)
print("Key           :", key)
print("Encrypted Name:", encrypted)
print("Decrypted Name:", decrypted)