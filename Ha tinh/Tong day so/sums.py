fi=open('sums.inp')
n=int(fi.readline())
fi.close()
s=0
s1=0
if 1<=n<=10**9:
    for i in range(1,n+1):
        s+=(i+1)**2-i**2
fo=open('sums.out','w')
print(s,file=fo)
fo.close()
