n=int(input())
a=[[0 for i in range(n)]for i in range(n)]
A=[]
B=[]
for i in range(n):
    for j in range(n):
        a[i][j]=int(input())
del a[0][0]
del a[0][n-1]
del a[n-1][0]
del a[n-1][n-1]
for i in a:
    print(i)
for r in a:
    print(r)
for i in range(n):
    A.append(a[i][i])
    B.append(a[i][i])
for i in range(n):
    for j in range(n):
        if i+1>j+1:
            A.append(a[i][j])
        elif i+1<j+1:
            B.append(a[i][j])
print(sum(A))
print(sum(B))
