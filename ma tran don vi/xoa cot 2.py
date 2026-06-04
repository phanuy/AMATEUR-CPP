m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
s=0
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
for i in range(m):
    del a[i][1]
for i in a:
    print(i)
