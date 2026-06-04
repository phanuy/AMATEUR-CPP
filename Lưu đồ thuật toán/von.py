r,p=map(float,input().split())
n = int(input("Nhập thời hạn gửi (năm): "))
r=r*100
for i in range(1, n+1):
    v = p * (1 + r/100)**i
    print("Vốn tích luỹ sau năm", i, "là:", round(v))
