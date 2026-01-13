import socket
import threading

c = socket.socket()

c.connect(("localhost",9999))

print(c.recv(1024).decode())

key = 5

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
          print("Server says : ", decrypt(Cipher,key))
        except:
            break


def send_thread(c):
    while True:
        msg = input("write message for server : ")
        c.send(bytes(encrypt(msg,key),'utf-8'))

threading.Thread(target=recv_thread,args=(c,),daemon=True).start()
threading.Thread(target=send_thread,args=(c,),daemon=False).start()
