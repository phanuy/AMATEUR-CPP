n=int(input('nhap n:'))
a=list(map(float,input().split()))
d=0
for i in range(0,n):
    if a[i]<0:
        print(a[i])
        d+=1
        break
if d!=1:
    print('-1')
