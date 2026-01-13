# Permutation Tables
P10 = (3, 5, 2, 7, 4, 10, 1, 9, 8, 6)
P8 =  (6, 3, 7, 4, 8, 5, 10, 9)
IP =  (2, 6, 3, 1, 4, 8, 5, 7)
IP_inv = (4, 1, 3, 5, 7, 2, 8, 6)
EP =  (4, 1, 2, 3, 2, 3, 4, 1)
P4 =  (2, 4, 3, 1)
S0 = [[1, 0, 3, 2], [3, 2, 1, 0], [0, 2, 1, 3], [3, 1, 3, 2]]
S1 = [[0, 1, 2, 3], [2, 0, 1, 3], [3, 0, 1, 0], [2, 1, 0, 3]]

# Helper Functions
def permute(bits, table): return [bits[i-1] for i in table]
def shift(bits, n): return bits[n:] + bits[:n]
def xor(b1, b2): return [x^y for x, y in zip(b1, b2)]

def f_k(bits, key):
    L, R = bits[:4], bits[4:]
    temp = xor(permute(R, EP), key) # Expansion + XOR
    # S-Box Lookup
    l_val = S0[int(f"{temp[0]}{temp[3]}", 2)][int(f"{temp[1]}{temp[2]}", 2)]
    r_val = S1[int(f"{temp[4]}{temp[7]}", 2)][int(f"{temp[5]}{temp[6]}", 2)]
    # Convert back to bits
    res = [int(x) for x in f"{l_val:02b}" + f"{r_val:02b}"]
    return xor(L, permute(res, P4)) + R

# --- MAIN ---
key = [1,0,1,0,0,0,0,0,1,0]
msg = [1,0,0,1,0,1,1,1]

# Key Generation
p10 = permute(key, P10)
L, R = p10[:5], p10[5:]
k1 = permute(shift(L,1)+shift(R,1), P8)
k2 = permute(shift(L,3)+shift(R,3), P8) # Shift 3 because 1+2

# Encryption
ip = permute(msg, IP)
fk1 = f_k(ip, k1)           # Round 1
swapped = fk1[4:] + fk1[:4] # Swap
fk2 = f_k(swapped, k2)      # Round 2
cipher = permute(fk2, IP_inv)

print(f"Plaintext: {msg}")
print(f"Ciphertext: {cipher}")