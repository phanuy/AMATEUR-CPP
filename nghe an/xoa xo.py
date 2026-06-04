# Nhập số chữ số và số chữ số cần loại bỏ từ bàn phím
num_digits, num_to_remove = map(int, input("Nhập số chữ số và số chữ số cần loại bỏ: ").split())

# Nhập số có chữ số từ bàn phím
number = list(map(int, input("Nhập số có chữ số: ")))

# Sắp xếp danh sách chữ số theo thứ tự giảm dần
number.sort(reverse=True)
print(number)
# Loại bỏ số lượng chữ số cần loại bỏ từ danh sách chữ số
for _ in range(num_to_remove):
    number.pop()

# Chuyển danh sách chữ số thành một số nguyên
result = int("".join(map(str(number))))

# In kết quả
print(result)
