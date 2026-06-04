def kthh(a):
    sa=0
    for i in range(1,a):
        if a%i==0:
            sa+=i
    if sa==a:
        return True
    else:
        return False
m=int(input())
n=int(input())
a=[[0 for i in range(n)]for i in range(m)]
s=0
for i in range(m):
    for j in range(n):
        a[i][j]=int(input())
for r in a:
    print(r)
for i in range(n):
    for j in range(m):
        if kthh(a[i][j]):
            print(a[i][j])
