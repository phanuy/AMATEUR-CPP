import math
def ktscp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
a=list(map(int,input().split()))
b=[]
for i in a:
    b.append(i)
    if ktscp(i):
        b.remove(i)
print(b)
