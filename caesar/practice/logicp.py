def encrypt(text,key):
    result=""
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord('a')
            result+=chr((ord(char)-base+key)%26 + base)

        else:
            result+=char

    return result

def decrypt(text,key):
    return encrypt(text,-key)

x= "Hello I am Arshad"

print(encrypt(x,5))
print(decrypt(encrypt(x,5),5))