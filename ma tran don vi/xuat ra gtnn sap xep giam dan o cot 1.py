m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
print(a)
A=[]
s=0
s2=0
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
A.sort()
A.reverse()
for i in range(n-1):
    for j in range(i+1,n):
        if a[0][i]<a[0][j]:
            a[0][i],a[0][j]=a[0][j],a[0][i]
B=[]
for i in a:
    print(i)
for i in range(m):
    for j in range(n):
        if a[i][j]%3==0:
            s1=a[i][j]
            B.append(s1)
print(min(B))
