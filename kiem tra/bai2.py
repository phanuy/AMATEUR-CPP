def bacthang(n):
    while n!=0:
        i=n%10
        n=n//10
        if n<=i:
            return True
        else:
            return False
import math
a=int(input('a='))
b=int(input('b='))
if 10<a<=b:
    d=0
    uoc=math.gcd(a,b)
    print(uoc)
    t=round(a/uoc)
    m=round(b/uoc)
    print(t,'/',m)
    def ktscp(a):
        if round(math.sqrt(a))**2==a:
            return True
        else:
            return False
    for i in range(a,b):
        if ktscp(i):
            print(i)
    for j in range(a,b+1):
        if bacthang(j):
            d+=1
    print(d)
else:
    print('Vui long nhap dung dieu kien!')
