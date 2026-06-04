n=int(input('nhap n:'))
a=list(map(float,input().split()))
ma=a[0]
for i in range(0,n):
    if a[i]>ma:
        ma=a[i]
print(ma)
