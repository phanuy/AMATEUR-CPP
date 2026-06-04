def calculate_rectangle_area(width, height):
    return width * height

def find_maximum_minimum_area(n):
    # Tạo danh sách các que tính
    sticks = [4] * n

    # Sắp xếp que tính theo chiều giảm dần
    sticks.sort(reverse=True)

    # Tính tổng diện tích lớn nhất
    max_area = calculate_rectangle_area(sticks[0], sticks[1]) * 2
    for i in range(2, n, 2):
        area = calculate_rectangle_area(sticks[i], sticks[i+1])
        max_area += area

    # Tính tổng diện tích nhỏ nhất
    min_area = 0
    for stick in sticks:
        min_area += calculate_rectangle_area(1, stick)

    return max_area, min_area

# Đọc dữ liệu vào
n = int(input("Nhập số lượng que tính (n): "))

# Tìm giá trị lớn nhất và nhỏ nhất của tổng diện tích
max_area, min_area = find_maximum_minimum_area(n)

# In kết quả
print(f"Giá trị lớn nhất của tổng diện tích: {max_area}")
print(f"Giá trị nhỏ nhất của tổng diện tích: {min_area}")
