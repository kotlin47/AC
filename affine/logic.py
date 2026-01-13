def encrypt(text,a,b):
    result=""
    for char in text:
        if char.isalpha(): 
         base = ord('A') if char.isupper() else ord('a')
         result += chr(((ord(char)-base)*a+b)%26+base)
        else : 
           result += char
    return result

def decrypt(cipher,a,b):
    a_inv = pow(a,-1,26)

    msg = encrypt(cipher,a_inv,-b*a_inv)
    return msg


print(encrypt("hello how are you",3,5))

print(decrypt("armmv avt fer zvn",3,5))
