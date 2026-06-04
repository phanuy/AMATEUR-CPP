n=int(input())
a=list(map(int,input().split()))
b=[0]*n
ma=0
for i in range(1,n):
    if a[i]<0 and a[i-1]>0 or a[i-1]<0 and a[i]>0:
        b[i]=b[i-1]+1
    if b[i]>ma:
        ma=b[i]
        vt=i
for i in range(vt-ma,vt+1):
    print(a[i],end=' ')
