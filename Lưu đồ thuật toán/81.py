n,m=map(int,input().split())
a=[]
b=[]
import random
while len(a)!=n:
    a.append(random.randrange(-100,100))
print(a)
while len(b)!=m:
    b.append(random.randrange(-100,100))
print(b)
c=a
d=b
a.sort()
b.sort()
print(a)
print(b)
e=c+d
e.sort()
e.reverse()
print(e)
