n=int(input('nhap n:'))
a=list(map(float,input().split()))
mi=a[0]
vt=0
for i in range(0,n):
    if a[i]<mi:
        mi=a[i]
        vt=i+1
print(vt)
