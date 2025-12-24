import base64

def caesar_cipher(text, shift, encrypt=True):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            shift_val = shift if encrypt else -shift
            result += chr((ord(char) - start + shift_val) % 26 + start)
        else:
            result += char
    return result


def xor_cipher(text, key):
    result = ""
    for i in range(len(text)):
        result += chr(ord(text[i]) ^ ord(key[i % len(key)]))
    return result


def base64_encode(text):
    return base64.b64encode(text.encode()).decode()


def base64_decode(text):
    return base64.b64decode(text.encode()).decode()


def main():
    print("🔐 Text Security Tool")

    while True:
        print("\nMenu:")
        print("1. Caesar Encrypt")
        print("2. Caesar Decrypt")
        print("3. XOR Encrypt/Decrypt")
        print("4. Base64 Encode")
        print("5. Base64 Decode")
        print("6. Exit")

        choice = input("Choose (1-6): ")

        if choice == "1":
            text = input("Enter text: ")
            shift = int(input("Enter shift: "))
            print("Encrypted:", caesar_cipher(text, shift, True))

        elif choice == "2":
            text = input("Enter text: ")
            shift = int(input("Enter shift: "))
            print("Decrypted:", caesar_cipher(text, shift, False))

        elif choice == "3":
            text = input("Enter text: ")
            key = input("Enter secret key: ")
            encrypted = xor_cipher(text, key)
            print("Result:", encrypted)

        elif choice == "4":
            text = input("Enter text: ")
            print("Encoded:", base64_encode(text))

        elif choice == "5":
            text = input("Enter Base64 text: ")
            try:
                print("Decoded:", base64_decode(text))
            except:
                print("❌ Invalid Base64")

        elif choice == "6":
            print("Goodbye! 🔓")
            break
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()
