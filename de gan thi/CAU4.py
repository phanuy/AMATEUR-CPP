def dx(n):
    s=str(n)
    return s[::-1]
def gcd(n):
    import math
    n1=int(dx(n))
    gcd=math.gcd(n,n1)
    if gcd==1:
        return True
    else:
        return False
fi=open('NTCN.inp')
k=int(fi.readline())
fi.close()
fo=open('NTCN.out','w')
start=10**(k-1)
end=(10**k)-1
for i in range(start,end+1):
    if gcd(i):
        print(i,end=' ',file=fo)
fo.close()
