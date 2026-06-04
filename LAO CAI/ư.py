def calculate_expression(n, k):
    numerator = 2 * n**3 + 3 * n**2 + n
    denominator = 6
    result = numerator * k // denominator
    return result

# Tính giá trị khi n = 3 và k = 10**20
n = 3
k = 10**20
result = calculate_expression(n, k)
print("Kết quả khi n = 3 và giới hạn là 10^20:", result)
