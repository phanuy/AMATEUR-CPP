def uoc(n):
    d=0
    for i in range(1,n+1):
        if n%i==0:
            d+=1
    return d

a=list(map(int,input().split()))
n=len(a)
ma=0
g=0
vt=[]
b=[]
c=[]
for i in a:
    k=uoc(i)
    b.append(k)
    if k>ma:
        ma=k
        vt=[i]
    elif k==ma:
        vt.append(i)
c.append(a[g])
d=[]
d=vt
f=0
ma=max(b)
if b.count(ma)==len(b):
    print('khong co')
else:
    for i in vt:
        print(i,end=' ')
