
n=int(input())
a=list(map(int,input().split()))
ma=1
d=1
c=0
vt=0
b=[0]*n
for i in range(1,len(a)):
    if a[i]>a[i-1]:
        b[i]=b[i-1]+1
    if b[i]>ma:
        ma=b[i]
        vt=i
for i in range(vt-ma,vt+1):
    print(a[i],end=' ')
