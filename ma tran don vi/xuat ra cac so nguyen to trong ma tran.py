def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
m=int(input())
n=int(input())
a=[[0 for i in range(n)]for j in range(m)]
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
for i in range(n):
    for j in range(m):
        if ktnt(a[i][j]):
            print(a[i][j],end=' ')
