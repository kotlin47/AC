import hashlib

def hash(msg):
    hasher = hashlib.sha1()
    msg_bytes = msg.encode("utf-8")
    hasher.update(msg_bytes)
    hash = hasher.hexdigest()

    return hash


def main():
    msg = input("Enter Your message : ")
    sha1 = hash(msg)

    print("-"*50)
    print(f"sha-1 of your message : {sha1}")
    print(f"hash length           : {len(sha1)}")
    print(f"hash bits             : {len(sha1)*4}")

main()