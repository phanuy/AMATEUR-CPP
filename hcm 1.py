n = int(input())
total_sum = 0  # Biến tổng để tích lũy kết quả
for i in range(n):
    s = int(input())
    s1 = s
    a = []
    while s != 0:
        digit = s % 10
        s = s // 10
    s2 = s1 % 10
    d = str(s1)
    d1 = d[:-1]
    d2 = int(d1)
    a.append(d2 ** s2)
    result = sum(a)
    total_sum += result  # Cộng kết quả vào biến tổng
    print(result)
print("Tổng của tất cả các kết quả:", total_sum)
