n=int(input('nhap n:'))
a=list(map(float,input().split()))
d=0
vt=0
for i in range(0,n):
    if a[i]%2==0:
        d+=1
        vt=d   
print(vt)
