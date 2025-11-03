def caesar_cipher(text, shift, mode):
    result = ""
    shift = shift % 26
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            if mode == "encrypt":
                result += chr((ord(char) - base + shift) % 26 + base)
            elif mode == "decrypt":
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char 
    return result
print("=== Caesar Cipher Program ===")
message = input("Enter your message: ")
shift = int(input("Enter shift value (e.g., 3): "))

print("\nChoose an option:")
print("1. Encrypt the message")
print("2. Decrypt the message")

choice = input("Enter your choice (1/2): ")

if choice == "1":
    encrypted_text = caesar_cipher(message, shift, "encrypt")
    print("\n🔒 Encrypted Message:", encrypted_text)
elif choice == "2":
    decrypted_text = caesar_cipher(message, shift, "decrypt")
    print("\n🔓 Decrypted Message:", decrypted_text)
else:
    print("\n❌ Invalid choice! Please enter 1 or 2.")