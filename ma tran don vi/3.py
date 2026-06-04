m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
print(a)
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
ma=0
for i in range(m):
    s=0
    for j in range(n):
        s+=a[i][j]
    print(s)
    if s>ma:
        ma=s
print(ma)
