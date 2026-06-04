def tim_chu_so_lon_nhat(n):
    if n < 10:
        return n
    else:
        max_chu_so = tim_chu_so_lon_nhat(n // 10)
        return max(max_chu_so, n % 10)

n = int(input())
chu_so_lon_nhat = tim_chu_so_lon_nhat(n)
print("Chữ số lớn nhất của số", n, "là:", chu_so_lon_nhat)
