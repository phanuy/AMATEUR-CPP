n=int(input())
a=list(map(int,input().split()))
ma=0
ma1=0
vt=0
for i in range(1,n):
    if a[i]>ma:
        ma=a[i]
for i in range(1,n):
    if a[i]>ma1 and a[i]!=ma:
        ma1=a[i]
        vt=i+1
if ma1==0 and vt==0:
    print('khong co')
else:
    print(ma1)
    print(vt)
