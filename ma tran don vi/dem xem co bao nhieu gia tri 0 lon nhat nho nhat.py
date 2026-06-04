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
d=0
d1=0
d2=0
ma=a[0][0]
mi=a[0][0]
for i in range(n):
    for j in range(m):
        s=a[i][j]
        if a[i][j]==2:
            d+=1
        if a[i][j]>=ma:
            ma=a[i][j]
            d1+=1
        if a[i][j]<=mi:
            mi=a[i][j]
            d2+=1
print(d)
print(ma)
print(mi)
