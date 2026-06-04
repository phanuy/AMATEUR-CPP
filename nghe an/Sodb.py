def nt(n):
    f=[True]*(n+1)
    f[0]=False
    f[1]=False
    p=2
    while p*p<=n:
        if f[p]:
            for i in range(p*p,n+1,p):
                f[i]=False
        p+=1
    a=set()
    for i in range(2,n+1):
        if f[i]==True:
            a.add(i)
    return a

a=list(map(int,input().split()))
n=len(a)
if n<1000000:
    n1=10000
else:
    n1=1000000
a.append(0)
b=[0]*n
pr=nt(n1)
for i in range(n):
    if a[i-1] in pr and a[i+1] in pr:
        b[i]=1
if b.count(1)==0:
    print(0)
else:
    for i in range(len(b)-1,-1,-1):
        if b[i]==1:
            print(i+1)
            break
