import socket
import threading
c= socket.socket()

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
            print("\nServer Says : ",msg)
            print("Performing Decryption using k=5.....")
            print("Decryption : ", decrypt(msg,key))
        except:
            break

def send_thread(c):
    while True:
        text = input("Enter a message for Server : ")
        c.send(bytes(encrypt(text,key),'utf-8'))

c.connect(('localhost',9999))

print(c.recv(1024).decode())
key = 5

threading.Thread(target=recv_thread,args=(c,),daemon=True).start()  
threading.Thread(target=send_thread,args=(c,),daemon=False).start() 



 
