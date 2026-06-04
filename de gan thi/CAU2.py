def giaithua(n):
    if n==1:
        return 1
    return n*(giaithua(n-1))
fi=open('SUM.inp')
k=float(fi.readline())
fi.close()
fo=open('SUM.out','w')
n=3
s=1+1/giaithua(n)+1/2
print(s)
while s<k:
    n+=1
    s=1+(1/giaithua(n))+1/2
print(s,file=fo)
fo.close()
