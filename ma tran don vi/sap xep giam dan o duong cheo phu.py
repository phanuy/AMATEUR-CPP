n=int(input())
a=[[0 for i in range(n)]for i in range(n)]
print(a)
A=[]
s=0
s2=0
for i in range(n):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
for i in range(n):
    for j in range(n):
        if i+j==n-1:
            A.append(a[i][j])
A.sort()
A.reverse()
for i in range(n):
    for j in range(n):
        if i+j==n-1:
            a[i][j]=A[i]
for i in a:
    print(i)
