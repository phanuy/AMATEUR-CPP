def tong(k,m):
    s=0
    for i in range(1,m+1):
        s+=k**i
    return s
n=int(input('n='))
x=int(input('x='))
print(tong(x,n))
