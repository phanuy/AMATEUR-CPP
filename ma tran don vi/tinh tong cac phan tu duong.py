m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
print(a)
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
d=0
for i in range(m):
    for j in range(n):
        if a[i][j]>0:
            d+=a[i][j]
print(d)
