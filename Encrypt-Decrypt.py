def caesar_encrypt(text, key):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        elif char.islower():
            result += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        else:
            result += char
    return result


def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)


def main():
    print("1) Encrypt")
    print("2) Decrypt")
    choice = input("Choose an operation (1 or 2): ").strip()

    if choice not in ("1", "2"):
        print("Invalid choice.")
        return

    text = input("Enter the text: ")

    try:
        key = int(input("Enter the numeric key: "))
    except ValueError:
        print("The key must be an integer.")
        return

    if choice == "1":
        print("Encryption result:", caesar_encrypt(text, key))
    else:
        print("Decryption result:", caesar_decrypt(text, key))


if __name__ == "__main__":
    main()
