def demsochuso(n):
    if n < 10:
        return 1
    else:
        return 1 + demsochuso(n // 10)

n = int(input())
sochuso = demsochuso(n)
print("Số lượng chữ số:", sochuso)
