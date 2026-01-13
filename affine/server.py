import socket
import threading

s = socket.socket()

print("Socket created!")

s.bind(("localhost",9999))

s.listen(3)

c,addr = s.accept()
print(f"Client with address : {addr} connected")

c.send(bytes("Welcome to Affine Cipher",'utf-8'))

a= 3
b=5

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


def recv_thread(c):
    while True: 
        try: 
          Cipher =   c.recv(1024).decode()
          if not Cipher:
              break
          print("Client says : ", decrypt(Cipher,a,b))
        except:
            break


def send_thread(c):
    while True:
        msg = input("write message for client : ")
        c.send(bytes(encrypt(msg,a,b),"utf-8"))


threading.Thread(target=recv_thread,args=(c,),daemon=True).start()
threading.Thread(target=send_thread,args=(c,),daemon=False).start()


