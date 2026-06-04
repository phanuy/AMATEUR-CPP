import math
def ktcp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
n=int(input('nhap n:'))
for i in range(1,n):
    if ktcp(i):
        print(i)
