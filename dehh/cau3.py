m,n=map(int,input().split())
a=[]
for i in range(m):
    k=list(map(int,input().split()))
    a.append(k)
a=[list(i) for i in zip(*a)]
mi=a[0][0]
s=0
for i in range(m):
    s=0
    for j in range(n):
        s+=a[i][j]
        if s<mi:
            mi=s
print(mi)
