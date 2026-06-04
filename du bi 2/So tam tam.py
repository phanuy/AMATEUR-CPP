def find_numbers():
    numbers = []
    for num in range(100, 1000):
        reverse_num = int(str(num)[::-1])  # Số đảo ngược của num
        gcd = compute_gcd(num, reverse_num)  # Ước chung lớn nhất của num và reverse_num
        if gcd == 1:
            numbers.append(num)
    return numbers

def compute_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Gọi hàm để tìm các số thỏa mãn yêu cầu
result = find_numbers()

# In kết quả
print("Các số có 3 chữ số mà ước chung lớn nhất với số đảo ngược là 1:")
print(result)
