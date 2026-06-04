def tong():
    s=0
    n=int(input('n='))
    x=int(input('x='))
    for i in range(1,n+1):
        s+=x**i
    return s
print(tong())
