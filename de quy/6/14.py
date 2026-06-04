def tinh_tong_hieu_tich_thuong(n):
    if n < 10:
        return n, 0, n, 1

    chu_so = n % 10
    tong, hieu, tich, thuong = tinh_tong_hieu_tich_thuong(n // 10)

    tong += chu_so
    hieu = tich - tong
    tich *= chu_so
    thuong = tich / tong

    return tong, hieu, tich, thuong

n = int(input())
tong, hieu, tich, thuong = tinh_tong_hieu_tich_thuong(n)
print("Tổng các chữ số:", tong)
print("Hiệu các chữ số:", hieu)
print("Tích các chữ số:", tich)
print("Thương các chữ số:", thuong)
