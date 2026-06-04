import math
for i in range(4):
    a,b,c=map(int,input().split())
    s=math.gcd(a,b,c)
    s1=(a*b*c)/s
    print(s1)
