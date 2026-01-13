import socket 
import threading
s= socket.socket()
key = 5
print("Socket created Successfully!")

s.bind(("localhost",9999))
s.listen(3)

print("Waiting for Connections...")
c,addr = s.accept()
print("Connected with client address : ", addr)

c.send(bytes("WElcome to Ceaser Cipher !","utf-8"))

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


def recv_thread(c):
    while True: 
        try: 
          Cipher =   c.recv(1024).decode()
          if not Cipher:
              break
          print("Client says : ", decrypt(Cipher,key))
        except:
            break


def send_thread(c):
    while True:
        msg = input("write message for client : ")
        c.send(bytes(encrypt(msg,key),"utf-8"))

threading.Thread(target=recv_thread,args=(c,),daemon=True).start()
threading.Thread(target=send_thread,args=(c,),daemon=False).start()


