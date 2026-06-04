fi=open('SQUARE.inp')
n,k=map(int,fi.readline().split())
fi.close()
fo=open('SQUARE.out','w')
import math
def ktscp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
d=0
for i in range(k,n+1):
    if ktscp(i):
        d+=1
print(d,file=fo)
fo.close()
