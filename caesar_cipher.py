def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            # Determine ASCII base for uppercase or lowercase letters
            base = ord('A') if char.isupper() else ord('a')

            # Shift character and wrap around alphabet
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result += new_char
        else:
            # Keep spaces, numbers, and symbols unchanged
            result += char

    return result


print("=== Caesar Cipher Program ===")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

choice = input("Type 'encrypt' to encrypt or 'decrypt' to decrypt: ").lower()

if choice in ["encrypt", "decrypt"]:
    output = caesar_cipher(message, shift, choice)
    print(f"\nResult: {output}")
else:
    print("Invalid choice! Please enter 'encrypt' or 'decrypt'.")
