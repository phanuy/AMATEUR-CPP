fi=open('BCNN.inp')
a=int(fi.readline())
b=int(fi.read())
fi.close()
if 1<=a and b<=10**3:
    import math
    ucln=math.gcd(a,b)
    bcnn=a*b/ucln
    fo=open('BCNN.out','w')
    print(round(bcnn),file=fo)
    fo.close()
