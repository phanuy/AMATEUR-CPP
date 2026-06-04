a=[]
n,m=map(int,input().split())
for i in range(n):
    k=list(map(int,input().split()))
    a.append(k)
ma=0
d=0
for i in range(n):
    for j in range(m):
        print(a[i][j])
