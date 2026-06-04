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
mi=9
d=0
for i in range(n):
    for j in range(m):
        if (i+1)%2==0:
            s=a[i][j]
            if s<mi:
                mi=s
print(mi)

