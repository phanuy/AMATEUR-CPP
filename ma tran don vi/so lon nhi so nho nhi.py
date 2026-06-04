m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
print(a)
s=0
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
ma1=0
mi1=a[1][0]
ma=0
mi=a[0][0]
for i in range(m):
    for j in range(n):
        if a[i][j]>ma:
            ma=a[i][j]
        if a[i][j]<mi:
            mi=a[i][j]
for i in range(m):
    for j in range(n):
        if a[i][j]>ma1 and a[i][j]!=ma:
            ma1=a[i][j]
        if a[i][j]<mi1 and a[i][j]!=mi:
            mi1=a[i][j]
print(ma1)
print(mi1)
