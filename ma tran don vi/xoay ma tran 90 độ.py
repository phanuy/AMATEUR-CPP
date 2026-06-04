def matran(a):
    m=len(a)
    n=len(a[0])
    matrann=[[0]*m for i in range(n)]
    for i in range(m):
        for j in range(n):
            matrann[j][m-i-1]=a[i][j]
    return matrann
m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for i in a:
    print(i)
c=matran(a)
for i in c:
    print(i)

    
