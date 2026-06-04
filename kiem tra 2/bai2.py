a=int(input('a='))
b=int(input('b='))
c=int(input('c='))
if a and b and c<10**5:
    print(max(a,b,c))
    import math
    print(math.gcd(a,b,c))
    if a**2+b**2==c**2:
        print('la ba so Pitago')
    else:
        print('khong phai la ba so pitago')
