def tinh_so_con_virus(n):
    if n == 0:
        return 1
    else:
        return 2 * tinh_so_con_virus(n - 1)

n = int(input())
so_con_virus = tinh_so_con_virus(n)
print("Số con vi-rút sau", n, "giờ:", so_con_virus)
