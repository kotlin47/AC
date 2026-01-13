import math
def encrypt_column_transposition(msg,key):
    arr = []

    for i in range(0,len(msg), key):
        arr.append(list(msg[i:i+key]))
    
    for x in arr:
        print(x)

    cipher = ""
    for col in range(key):
        for rows in arr:
            if col<len(rows):
                cipher += rows[col]
    
    print(cipher)

def decrypt(cipher, key):
    total_len = len(cipher)
    base_rows = total_len // key      
    remainder = total_len % key       
    
    arr = []
    current_index = 0
    
    for i in range(key):
        if i < remainder:
            col_height = base_rows + 1
        else:
            col_height = base_rows
            
        chunk = list(cipher[current_index : current_index + col_height])
        arr.append(chunk)
        
        current_index += col_height

    plaintext = ""
    for x in range(base_rows + 1):
        for i in range(key):
            if x < len(arr[i]):
                plaintext += arr[i][x]

    print(plaintext)




encrypt_column_transposition("abcdefg",4)
decrypt("aebfcgd",4)