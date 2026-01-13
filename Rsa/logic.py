import random
import math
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

cipher = encrypt(22,e,n)
print(cipher)
print(decrypt(cipher,d,n))