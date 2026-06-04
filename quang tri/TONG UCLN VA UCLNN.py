def ucln(a,b):
    import math
    return math.gcd(a,b)
def uclnn(a,b):
    uclnn=ucln(a,b)
    ucln2=0
    for i in range(min(a,b),1,-1):
        if a%i==0 and b%i==0 and i!=uclnn:
            ucln2=i
            break
    return ucln2
a,b=map(int,input().split())
s=ucln(a,b)
s1=uclnn(a,b)
if s1==0:
    print(-1)
else:
    print(s+s1)
