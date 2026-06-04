fi=open('BINHPHUONG.inp')
n=int(fi.read())
fi.close()
if 0<n<10**4:
    n1=n
    s=0
    while n!=0:
        i=n%10
        n=n//10
        s+=i**2
    fo=open('BINHPHUONG.out','w')
    print(s,file=fo)
    fo.close()
