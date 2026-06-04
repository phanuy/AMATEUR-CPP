m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
print(a)
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
ma=0
A=[]
B=[]
C=[]
D=[]
for i in range(m):
    s=0
    s1=1
    for j in range(n):
        if a[i][j]>0:
            s+=a[i][j]
            s1=s1*a[i][j]
    A.append(s)
    B.append(s1)
print(A)
print(B)
for i in range(m):
    s=0
    s1=1
    for j in range(n):
        if a[i][j]>0:
            s+=a[j][i]
            s1=s1*a[j][i]
    C.append(s)
    D.append(s1)
print(C)
print(D)
