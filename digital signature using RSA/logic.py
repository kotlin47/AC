import hashlib
from Crypto.PublicKey import RSA

# ==========================================
# 1. SETUP: GENERATE KEYS (The "Identity")
# ==========================================
print("--- 1. GENERATING KEYS ---")
# In real life, the Receiver needs the Sender's Public Key to verify.
key = RSA.generate(1024) 

n = key.n # Modulus
e = key.e # Public Exponent
d = key.d # Private Exponent

sender_pub = (e, n)  # Shared with the world
sender_priv = (d, n) # KEPT SECRET
print("Keys generated successfully.\n")


# ==========================================
# 2. HELPER FUNCTION (The Math)
# ==========================================
def get_hash_int(message):
    """Turns a string message into a large integer hash."""
    sha = hashlib.sha256()
    sha.update(message.encode('utf-8'))
    # Convert Hex hash to Integer so we can do math on it
    return int(sha.hexdigest(), 16)


# ==========================================
# 3. SENDER LOGIC (Signing)
# ==========================================
print("--- 2. SENDER: SIGNING A MESSAGE ---")
message = "This is a pure logic test."
print(f"Original Message: {message}")

# A. Hash the message
msg_hash = get_hash_int(message)
print(f"Message Hash (Integer): {msg_hash}")

# B. Sign the hash using PRIVATE KEY (d)
# Math: Signature = (Hash ^ d) % n
signature = pow(msg_hash, sender_priv[0], sender_priv[1])
print(f"Digital Signature: {signature}\n")


# ==========================================
# 4. RECEIVER LOGIC (Verifying)
# ==========================================
print("--- 3. RECEIVER: VERIFYING THE MESSAGE ---")

# The receiver gets 'message' and 'signature'. 
# They ONLY have the Public Key (e, n).

# A. Calculate hash of the message they received
calculated_hash = get_hash_int(message)

# B. Decrypt the signature using PUBLIC KEY (e)
# Math: Recovered_Hash = (Signature ^ e) % n
recovered_hash = pow(signature, sender_pub[0], sender_pub[1])

print(f"Calculated Hash: {calculated_hash}")
print(f"Recovered Hash:  {recovered_hash}")

if calculated_hash == recovered_hash:
    print("Result: ✅ SIGNATURE VALID (The message is authentic)")
else:
    print("Result: ❌ SIGNATURE INVALID (Tampered or Fake)")


# ==========================================
# 5. DEMONSTRATION OF TAMPERING (Logic Check)
# ==========================================
print("\n--- 4. HACKER SCENARIO: TAMPERING ---")
# Let's say a hacker changes the message but keeps the old signature
tampered_message = "This is a HACKED message." 
print(f"Tampered Message: {tampered_message}")

# Verification Process again:
calc_hash_tampered = get_hash_int(tampered_message)
recov_hash_original = pow(signature, sender_pub[0], sender_pub[1])

if calc_hash_tampered == recov_hash_original:
    print("Result: ✅ SIGNATURE VALID")
else:
    print("Result: ❌ SIGNATURE INVALID (Hashes do not match!)")