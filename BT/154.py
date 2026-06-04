n=int(input('nhap n:'))
A=list(map(float,input().split()))
vt=0
mi=A[0]
d=0
for i in range(0,n):
    if A[i]<0:
        d+=1
        if A[i]<mi:
            mi=i
            vt=i+1
print(vt)
if d==0:
    print('-1')
