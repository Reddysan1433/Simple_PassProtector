def main():
    while True:
        encryptedString = input("Please enter the Encrypted data to Decrypt: ")
        try:
            decryptKey = int(input("Enter the Decryption key here (0 - 7): "))
        except ValueError:
            print("\nInvalid number")
            continue

        if not 0 <= decryptKey <= 7:
            print("Please input only 0 - 7 numbers!!!")
            continue

        originalResults = []
        
        for char in encryptedString:
            finalCodepoint = ord(char)
            originalCodepoint = finalCodepoint - (decryptKey -1) + 1

            try:
                originalChar = chr(originalCodepoint)
                originalResults.append(originalChar)
            except ValueError:
                originalResults.append('?')

        print("\n-----Decryption-----")
        print(f"Decryptedd data: {''.join(originalResults)}")

if __name__ == "__main__":
    main()