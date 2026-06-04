def tong(a):
    s=0
    for i in range(1,a+1):
        s+=i
    return s
n=int(input('n='))
print(tong(n))
