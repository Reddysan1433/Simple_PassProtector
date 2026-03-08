def main():
    while True:
        inputString = input("Please enter the data to Encrypt: ")

        try:
            inputNumber = int(input("Please enter a Decryption Key (0 - 7): "))
        except ValueError:
            print ("\nInvalid nummber")
            continue

        if not 0 <= inputNumber <= 7:
            print("Please input only 0 - 7 numbers!!!")
            continue
        
        result = []

        for char in inputString:
            charCodepoint = ord(char)
            finalCodepoint = charCodepoint + inputNumber - 2
            finalChar = chr(finalCodepoint)
            result.append(finalChar)
              
        print("\n-----Encryption-----\n")
        print(f"Entered data to Encrypt: {inputString}")
        print(f"Entered Decryption Key: {inputNumber}")
        print(f"\nEncrypted data: {''.join(result)}")


if __name__ == "__main__" :
    main()