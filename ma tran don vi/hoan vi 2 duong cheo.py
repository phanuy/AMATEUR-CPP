m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
s=0
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
A=[]
B=[]
for i in range(m):
    A.append(a[0][i])
for i in range(m):
    B.append(a[1][i])
for i in range(m):
    a[0][i]=B[i]
for i in range(m):
    a[1][i]=A[i]
for i in a:
    print(i)
