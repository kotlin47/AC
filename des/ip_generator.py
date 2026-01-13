def cal(i):
    arr= [i]
    for x in range(0,7):
        arr.append(arr[x]+8)
    
    arr.reverse()
    print(arr)

cal(2)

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

ip_inv = [0] * 64


for current_position, value in enumerate(i_P):
    real_position = current_position + 1
    
    ip_inv[value - 1] = real_position

print("IP_inv = [")
for i in range(0, 64, 8):
    print(f"    {', '.join(str(x) for x in ip_inv[i:i+8])},")
print("]")