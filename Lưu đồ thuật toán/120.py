import math
def ktscp(a):
    if (round(math.sqrt(a)))**2==a:
        return True
    else:
        return False
n=int(input('n='))
for i in range(1,n):
    if ktscp(i):
        print(i,end=' ')
