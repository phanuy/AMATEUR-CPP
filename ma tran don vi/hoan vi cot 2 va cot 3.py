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
for i in range(n):
    A.append(a[i][1])
for i in range(n):
    B.append(a[i][2])
for i in range(m):
    a[i][1]=B[i]
for i in range(m):
    a[i][2]=A[i]
for i in a:
    print(i)
