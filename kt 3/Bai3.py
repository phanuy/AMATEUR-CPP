import math
def ktscp(a):
    if round(math.sqrt(a))**2==a:
        return True
    else:
        return False
n=int(input('n='))
if n>1:
    ma=0
    for i in range(1,n):
        if ktscp(i):
            if i>ma:
                ma=i
    print(ma)
    d=0
    maa=0
    mi=n%10
    d=0
    e=0
    def luythua(n):
        if n==0:
            return False
        while n!=1:
            if n%2!=0:
                return False
            n=n//2
        return True
    if luythua(n):
        print(n,'La luy thua cua 2')
    else:
        print(n,'Khong phai la luy thua cua 2')
    for i in range(1,n+1):
        for j in range(0,n+1):
            if 2**i+j==n:
                print(i,j)
