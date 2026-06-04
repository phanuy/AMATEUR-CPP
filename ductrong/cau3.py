def choose_gifts(N, M, gifts):
    sorted_gifts = sorted(gifts, reverse=True)
    diff = sorted_gifts[0] - sorted_gifts[M-1]
    chosen_gifts = sorted_gifts[:M]
    chosen_gifts.sort()

    return diff, chosen_gifts


# Nhập dữ liệu từ bàn phím
N, M = map(int, input("Nhập số N và số M: ").split())
gifts = list(map(int, input("Nhập giá trị của các món quà, cách nhau bởi khoảng trắng: ").split()))

# Tìm kết quả
diff, chosen_gifts = choose_gifts(N, M, gifts)

# In kết quả
print("Độ chênh lệch giữa món quà giá trị cao nhất và món quà giá trị thấp nhất:", diff)
print("Giá trị tăng dần của các món quà chọn mua:", chosen_gifts)
