def tinh_S(n):
    if n == 1:
        return 1/12
    else:
        return tinh_S(n-1) + 1/(n*(n+1))

n=int(input())
ket_qua = tinh_S(n)
print(ket_qua)
