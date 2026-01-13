P = 7 #prime no
G = 3 # primitive root of P

a = 7
b=15

x = pow(G,a,P)
y =pow(G,b,P)


ka = pow(y,a,P)
kb=pow(x,b,P)

print(ka,kb)