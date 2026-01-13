import socket
import random
import threading
import math

s = socket.socket()
print("Socket created!")
s.bind(("localhost",9999))
print("Waiting for connections...")
s.listen(3)
c,addr = s.accept()
print("connected with : ", addr)

p= 31
q=17
n = p*q
phi_n = (p-1)*(q-1)
e = 0
while True:
    e = random.randint(2,phi_n-1)
    if math.gcd(e,phi_n)==1:
        break
d = pow(e,-1,phi_n)
def encrypt(msg,e,n):
    return pow(msg,e,n)
def decrypt(cipher,d,n):
    return pow(cipher,d,n)

my_pub = (e,n)
my_priv = (d,n)

#handshake
c.send(f"{e},{n}".encode())
data =  c.recv(1024).decode().split(',')
other_pub = (int(data[0]),int(data[1]))

def recv_thread(c,my_priv):
    while True:
        try:
            cipher = int(c.recv(1024).decode())

            if not cipher:
             break
            # cipher = int(cipher)
            d,n = my_priv
            msg = decrypt(cipher,d,n)
            print("Client Says : ",msg)
        except:
             print("something went wrong")
             break
        
        


def send_thread(c,other_pub):
    e,n = other_pub
    while True:
        try:
            msg = int(input(f"Enter your msg (no. less than {n}) : "))

            cipher = encrypt(msg,e,n)
            c.send(bytes(str(cipher),'utf-8'))
        except:
             print("something went wrong")
             
             break
        

        
threading.Thread(target=recv_thread,args=(c,my_priv),daemon=True).start()
threading.Thread(target=send_thread,args=(c,other_pub),daemon=False).start()


        


