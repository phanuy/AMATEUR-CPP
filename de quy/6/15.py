def tinh_luy_thua(x, n):
    if n == 0:
        return 1
    elif n == 1:
        return x
    elif n % 2 == 0:
        return tinh_luy_thua(x, n // 2) ** 2
    else:
        return x * tinh_luy_thua(x, n // 2) ** 2

x = int(input())
n = int(input())
ket_qua = tinh_luy_thua(x, n)
print("Kết quả:", ket_qua)
