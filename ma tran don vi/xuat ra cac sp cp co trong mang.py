import math
def ktscp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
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
        if ktscp(a[i][j]):
            print(a[i][j])
