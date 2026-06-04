def count_operations(n, a):
    max_value = max(a)  # Tìm giá trị lớn nhất trong dãy a
    count = 0  # Số thao tác đã thực hiện

    while max_value % 2 == 0:
        max_value //= 2
        count += 1

    for i in range(n):
        if a[i] % max_value != 0:
            return -1  # Không thể đưa dãy về trạng thái yêu cầu

    return count

# Đọc dữ liệu vào
n = int(input())
a = list(map(int, input().split()))

# Gọi hàm và in kết quả
result = count_operations(n, a)
print(result)
