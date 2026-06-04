def calculate_cost(num_pages):
    if num_pages <= 100:
        cost_single_side = 1500
        cost_double_side = 2500
    else:
        cost_single_side = 2500
        cost_double_side = 2300

    num_double_sided = num_pages // 2  # Số lượng tờ giấy được phô tô 2 mặt
    num_single_sided = num_pages - num_double_sided  # Số lượng tờ giấy được phô tô 1 mặt

    cost = (num_single_sided * cost_single_side) + (num_double_sided * cost_double_side)
    return cost

# Đọc dữ liệu vào
num_pages = int(input("Nhập số lượng tờ giấy: "))

# Gọi hàm và in kết quả
result = calculate_cost(num_pages)
print("Số tiền ít nhất cần chi trả:", result)
