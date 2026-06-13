

def encrypt_decrypt_char(plaintext_char):
    #determines if the text is a alphabet character
    if plaintext_char.isalpha():
        first_alphabet_letter = 'a'
        #checks and switches the character to uppercase
        if plaintext_char.isupper():
            first_alphabet_letter = 'A'
            #encryption formula
            #new_char_position = -(old_char_position + 1) % 26
        old_char_position = ord(plaintext_char) - ord(first_alphabet_letter)
        new_char_position = 25 - old_char_position
        return chr(new_char_position + ord(first_alphabet_letter))
        return plaintext_char
    #encrypt decrypt method

def encrypt_decrypt(text):
    new_text = ''
    for char in text:
        new_text += encrypt_decrypt_char(char)
    return new_text

plaintext = input("Enter a message: ")

ciphertext = encrypt_decrypt(plaintext)
decrypted_plaintext = encrypt_decrypt(ciphertext)

print(f'Ciphertext: {ciphertext}')
print(f'Decrypted Plaintext: {decrypted_plaintext}')