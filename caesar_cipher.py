def encrypt(text, key):
    translate_word=""

    for i in range(len(text)):
        if text[i].isalpha():
            if text[i].isupper():
                char=chr((ord(text[i])- ord('A')+ key)%26+ ord('A'))
                translate_word += char
            else:
                char=chr((ord(text[i])- ord('a')+ key)%26 + ord('a'))
                translate_word += char
        else:
            translate_word += text[i]
        
    print(f"Encrypted form of your message is {translate_word}")


def decrypt(text, key):
    translate_word=""

    for i in range(len(text)):
        if text[i].isalpha():
            if text[i].isupper():
                char=chr((ord(text[i])- ord('A')- key)%26 +ord('A'))
                translate_word += char
            else:
                char=chr((ord(text[i])- ord('a')- key)%26 +ord('a'))
                translate_word += char
        else:
            translate_word += text[i]
            
    print(f"Decrypted form of your message is {translate_word}")


while True:
    choice=input("For encryption type 'encrypt', and for decryption 'decrypt'  ").lower()

    if choice=='encrypt':
        text=input("Enter words to convert into encrypted form  ")
        key=int(input("Choose the key"))
        encrypt(text, key)

    elif choice=='decrypt':
        text=input("Enter words to convert into decrypted form  ")
        key=int(input("Choose the key"))
        decrypt(text, key)

    else:
        print("Type correct word")

    user_choice=input("If you want to continue type 'Y' else for quit the game 'N'  ").upper()

    if user_choice=='N':
        break
