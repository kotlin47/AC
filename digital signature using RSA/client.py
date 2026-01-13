import socket
import threading
import hashlib
from Crypto.PublicKey import RSA 

# --- STEP 1: GENERATE MASSIVE KEYS ---
print("Generating massive RSA keys...")
key = RSA.generate(1024) 

n = key.n
e = key.e
d = key.d

my_pub = (e, n)
my_priv = (d, n)

# --- HELPER: HASHING ---
def get_hash_int(message):
    sha = hashlib.sha256()
    sha.update(message.encode('utf-8'))
    return int(sha.hexdigest(), 16)

# --- THREADS ---

def recv_thread(c, other_pub):
    sender_e, sender_n = other_pub
    while True:
        try:
            data = c.recv(4096).decode()
            if not data: break
            
            if "|||" in data:
                message, sig_str = data.split("|||")
                signature = int(sig_str)
                
                # VERIFY
                calculated_hash = get_hash_int(message)
                recovered_hash = pow(signature, sender_e, sender_n)
                
                print(f"\n[RECEIVED MSG]: {message}")
                if calculated_hash == recovered_hash:
                    print("Status: ✅ SIGNATURE VALID")
                else:
                    print("Status: ❌ SIGNATURE INVALID")
                    
        except Exception as e:
            print("Error:", e)
            break

def send_thread(c, my_priv):
    my_d, my_n = my_priv
    while True:
        try:
            msg = input()
            
            # SIGN
            msg_hash = get_hash_int(msg)
            signature = pow(msg_hash, my_d, my_n)
            
            # SEND
            packet = f"{msg}|||{signature}"
            c.send(packet.encode())
            
        except:
            break

# --- MAIN CONNECTION ---
c = socket.socket()
c.connect(("localhost", 9999))

# HANDSHAKE
# 1. Receive Server Key
data = c.recv(4096).decode().split(',')
other_pub = (int(data[0]), int(data[1]))

# 2. Send My Key
c.send(f"{e},{n}".encode())

print("Handshake Complete. Secure Chat Ready.\n")

threading.Thread(target=recv_thread, args=(c, other_pub), daemon=True).start()
threading.Thread(target=send_thread, args=(c, my_priv), daemon=False).start()