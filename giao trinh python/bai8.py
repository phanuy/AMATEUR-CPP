import math
def ktscp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
for i in range(2):
    n=int(input())
    if ktscp(n):
        print('Yes')
    else:
        print('No')
