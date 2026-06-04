def chuyen_sang_he_nhi_phan(n):
    if n == 0:
        return ""
    else:
        return chuyen_sang_he_nhi_phan(n // 2) + str(n % 2)

n = int(input())
he_nhi_phan = chuyen_sang_he_nhi_phan(n)
print("Hệ nhị phân của số", n, "là:", he_nhi_phan)
