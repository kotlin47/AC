import os 
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.hmac import HMAC

def main():
    key = os.urandom(32)
    print(f"Key is {key.hex()}")
    msg = "this is a message"
    print(f"original message : {msg}")

    hmac_engine = HMAC(key,hashes.SHA256(),backend=default_backend())
    hmac_engine.update(msg.encode())
    tag= hmac_engine.finalize()

    hmac_verifier = HMAC(key,hashes.SHA256(),backend=default_backend())
    hmac_verifier.update(msg.encode())

    try:
        hmac_verifier.verify(tag)
        print("Verification status : successfull")
    except Exception:
        print("verification status : fail") 

    msg_tamper = "this is a message"
    thmac_engine = HMAC(key,hashes.SHA256(),backend=default_backend())
    thmac_engine.update(msg_tamper.encode())

    try:
        thmac_engine.verify(tag)
        print("tamper check status : successfull")
        print("message is not tampered")
    except Exception:
        print("tamper check status : fail") 
        print("message has been tampered")

main()