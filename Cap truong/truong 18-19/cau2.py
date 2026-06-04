n=int(input())
a=list(map(int,input().split()))
ma=0
kq=0
c=[]
for i in range(n):
    b=a[i]
    d=0
    for j in range(n):
        if a[j]!=b and b%a[j]==0:
            d+=1
    if d>ma:
        ma=d
        c=[a[i]]
    elif d==ma:
        c.append(a[i])
if len(c)==1:
    print(c[0])
else:
    print('khong')

