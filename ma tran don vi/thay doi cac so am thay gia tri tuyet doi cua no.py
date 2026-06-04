m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
print(a)
A=[]
s=0
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
for i in range(m):
    for j in range(n):
        if a[i][j]<0:
            a[i][j]=abs(a[i][j])
for j in a:
    print(j)
            
