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
for i in range(n-1):
    for j in range(i+1,n):
        if a[i][1]<a[j][1]:
            a[i][1],a[j][1]=a[j][1],a[i][1]
for i in a:
    print(i)
