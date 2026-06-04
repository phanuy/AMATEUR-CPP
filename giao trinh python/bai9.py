import math
def ktscp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
for i in range(3):
    n=int(input())
    for i in range(2,n+1):
        if ktscp(i):
            print(i,end=' ')
    print()
