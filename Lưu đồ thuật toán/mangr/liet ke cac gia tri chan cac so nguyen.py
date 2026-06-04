n=int(input('nhap n:'))
d=0
a=list(map(int,input().split()))
for i in range(0,n):
    if a[i]%2==0:
        d+=i
print(d)
