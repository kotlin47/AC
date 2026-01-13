import socket 
import threading
s= socket.socket()
key = 5

def encrypt(text,key):
     result=""
     for char in text:
        if char.isalpha(): 
         base = ord('A') if char.isupper() else ord('a')
         result += chr((ord(char)-base+key)%26+base)
        else : 
           result += char
     return result

def decrypt(text,key):
    return(encrypt(text,-key))

def recv_thread(c):
    while True:
        try:
            msg=c.recv(1024).decode()
            if not msg:
                break
            print("\nClient Says : ",msg)
            print("Performing Decryption using k=5.....")
            print("Decryption : ", decrypt(msg,key))
        except:
            break

def send_thread(c):
    while True:
        text = input("Enter a message for client : ")
        c.send(bytes(encrypt(text,key),'utf-8'))
    
print("Socket created")

s.bind(('localhost',9999))

s.listen(3)
print('waiting for connections...')

c,addr = s.accept()
print("Connected with ",addr)
c.send(bytes("Welcome to Caesar Cipher Communication ",'utf-8'))

threading.Thread(target=recv_thread,args=(c,),daemon=True).start()  
threading.Thread(target=send_thread,args=(c,),daemon=False).start() 

