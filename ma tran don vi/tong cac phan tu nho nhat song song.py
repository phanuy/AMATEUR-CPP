n=int(input())
a=[[0 for i in range(n)]for i in range(n)]
A=[]
B=[]
d=0
c=[]
s=''
for i in range(n):
    for j in range(n):
        a[i][j]=int(input())
for i in a:
    print(a[i])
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
