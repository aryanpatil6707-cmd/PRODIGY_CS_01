
def caesar_cipher(message, shift, mode):

    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in message:

        if char.isupper():
            start = ord('A')
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char

        elif char.islower():
            start = ord('a')
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char

        else:
            result += char

    return result


print("===== CAESAR CIPHER =====")
print("1. Encrypt Message")
print("2. Decrypt Message")

choice = input("Enter your choice (1/2): ")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    output = caesar_cipher(message, shift, "encrypt")
    print("Encrypted Message:", output)

elif choice == "2":
    output = caesar_cipher(message, shift, "decrypt")
    print("Decrypted Message:", output)

else:
    print("Invalid Choice!")
