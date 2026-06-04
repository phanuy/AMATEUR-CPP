import math
def ktscp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
n=int(input('n='))
A=list(map(int,input().split()))
vt=0
for i in range(0,n):
    if ktscp(A[i]):
        vt=i+1
        print(vt)
