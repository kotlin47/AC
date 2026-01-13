import socket
import threading
import hashlib
from Crypto.PublicKey import RSA 

# --- STEP 1: GENERATE MASSIVE KEYS (1024 bits) ---
# This replaces the small p=31, q=17 logic
print("Generating massive RSA keys... (this may take a second)")
key = RSA.generate(1024) 

# Extract the numbers from the library object
n = key.n
e = key.e
d = key.d

my_pub = (e, n)
my_priv = (d, n)

# --- HELPER: HASHING ---
def get_hash_int(message):
    # 1. Hash the message (SHA-256)
    sha = hashlib.sha256()
    sha.update(message.encode('utf-8'))
    # 2. Convert Hex hash to Integer
    return int(sha.hexdigest(), 16)

# --- THREADS ---

def recv_thread(c, other_pub):
    sender_e, sender_n = other_pub
    while True:
        try:
            # Receive combined string: "Hello World|||3827462..."
            data = c.recv(4096).decode()
            if not data: break
            
            # Split Message and Signature
            if "|||" in data:
                message, sig_str = data.split("|||")
                signature = int(sig_str)
                
                # --- VERIFICATION LOGIC ---
                # 1. Calculate Hash of received message
                calculated_hash = get_hash_int(message)
                
                # 2. Decrypt Signature using SENDER'S PUBLIC KEY
                recovered_hash = pow(signature, sender_e, sender_n)
                
                print(f"\n[RECEIVED MSG]: {message}")
                if calculated_hash == recovered_hash:
                    print("Status: ✅ SIGNATURE VALID (Authentic)")
                else:
                    print("Status: ❌ SIGNATURE INVALID (Tampered)")
                    
        except Exception as e:
            print("Error:", e)
            break

def send_thread(c, my_priv):
    my_d, my_n = my_priv
    while True:
        try:
            msg = input() # Type text like "Hello"
            
            # --- SIGNING LOGIC ---
            # 1. Hash the message
            msg_hash = get_hash_int(msg)
            
            # 2. Sign the hash using MY PRIVATE KEY
            signature = pow(msg_hash, my_d, my_n)
            
            # 3. Send "Message|||Signature"
            packet = f"{msg}|||{signature}"
            c.send(packet.encode())
            
        except Exception as e:
            print("Error:", e)
            break

# --- MAIN CONNECTION ---
s = socket.socket()
s.bind(("localhost", 9999))
s.listen(1)
print(f"Server Keys Generated. Modulus Size: {n.bit_length()} bits")
print("Waiting for Client...")

c, addr = s.accept()
print("Connected!")

# HANDSHAKE: Exchange huge keys
# 1. Send My Public Key
c.send(f"{e},{n}".encode())

# 2. Receive Client Public Key
data = c.recv(4096).decode().split(',')
other_pub = (int(data[0]), int(data[1]))
print("Handshake Complete. Secure Chat Ready.\n")

# Start Threads
threading.Thread(target=recv_thread, args=(c, other_pub), daemon=True).start()
threading.Thread(target=send_thread, args=(c, my_priv), daemon=False).start()