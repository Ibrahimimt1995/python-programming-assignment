# caesar_cipher.py - Client 02

def encrypt_message(text, shift):
    result = ""
    for char in text:
        # Process uppercase letters
        if char.isupper():
            char_ascii = ord(char)
            new_ascii = char_ascii + shift
            if new_ascii > ord('Z'):
                new_ascii = new_ascii - 26
            result = result + chr(new_ascii)
        # Process lowercase letters
        elif char.islower():
            char_ascii = ord(char)
            new_ascii = char_ascii + shift
            if new_ascii > ord('a') + 25:
                new_ascii = new_ascii - 26
            result = result + chr(new_ascii)
        else:
            # Keep spaces and punctuation exactly as they are
            result = result + char
    return result

def decrypt_message(text, shift):
    # To decrypt, we just shift backwards by subtracting
    return encrypt_message(text, -shift)

def main():
    print("------------------")
    print("Caesar Cipher Cryptography Program")
    print("------------------")
    
    secret_msg = input("Enter your secret message text: ")
    shift_key = int(input("Enter key shift step integer value: "))
    
    encrypted = encrypt_message(secret_msg, shift_key)
    print("Encrypted text output: " + encrypted)
    
    decrypted = decrypt_message(encrypted, shift_key)
    print("Decrypted text backup verification: " + decrypted)

if __name__ == '__main__':
    main()
