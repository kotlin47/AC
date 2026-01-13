message = 0x9AB3D3287F3ADE21
print("original message : ")
print(hex(message))

message_str_bin = format(message,"064b")

i_P = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]

key = 0x8A1E34F1
print(f"Key : {hex(key)}")
ip_result = "".join(message_str_bin[i-1] for i in i_P)

print("ip result : ")
print(hex(int(ip_result,2)))

ip_result_int = int(ip_result,2)

L = (ip_result_int>>32)&0xFFFFFFFF
R= (ip_result_int)&0xFFFFFFFF
print(f" Left 1 : {hex(L)}   Right 1 : {hex(R)}")
def f(R,key):
    return R^key

def mixer(L,R,key):
    R2 = L^f(R,key)
    L2= R
    return L2,R2

L2,R2 = mixer(L,R,key)

print(f" Left 2 : {hex(L2)}   Right 2 : {hex(R2)}")

combined = (R2<<32)| L2 

combined_str_bin = format(combined,"064b")

f_P = [
    26, 50, 42, 34, 33, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 51, 32, 24, 16, 8,
    57, 49, 41, 58, 25, 17, 9, 1,
    59, 40, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]

fp_result = "".join(combined_str_bin[i-1] for i in f_P)
result = hex(int(fp_result,2))

print(f" final output : {result}")




