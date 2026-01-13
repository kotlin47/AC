import os
from cryptography.hazmat.primitives.ciphers import algorithms
from cryptography.hazmat.primitives.cmac import CMAC
from cryptography.hazmat.backends import default_backend

def main():
    key = os.urandom(16)
    print(f"Key is {key.hex()}")

    msg = "This is the message"
    print(f"Original message : {msg}")
    cmac_signer = CMAC(algorithms.AES(key),backend=default_backend())
    cmac_signer.update(msg.encode())
    tag = cmac_signer.finalize()
    print(f"generated CMAC : {tag.hex()}")

    cmac_verifier = CMAC(algorithms.AES(key),backend=default_backend())
    cmac_verifier.update(msg.encode())

    try:
        cmac_verifier.verify(tag)
        print("VERIFICATION RESULT : TRUE")
    except Exception:
        print("VERIFICATION RESULT : FALSE")

    tamper = "This is the message"
    Tcmac_verifier = CMAC(algorithms.AES(key),backend=default_backend())
    Tcmac_verifier.update(tamper.encode())

    try:
        Tcmac_verifier.verify(tag)
        print("tampering result RESULT : undected")
    except Exception:
        print("tampering RESULT : detected")

main()


    
