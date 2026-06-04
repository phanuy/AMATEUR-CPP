from math import gcd
a,b=map(int,input().split())
ucln=gcd(a,b)
s=a//ucln
s1=b//ucln
if s1<0:
    s1=s1*-1
    s=s*-1
print(s,s1)
