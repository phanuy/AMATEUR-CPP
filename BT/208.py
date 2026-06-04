import math
def ktscp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
A=list(map(int,input().split()))
n=len(A)
s=0
for i in range(0,n):
    if ktscp(A[i]):
        print(A[i])
        s+=A[i]
print(s)
