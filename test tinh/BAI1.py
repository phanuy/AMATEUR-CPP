fi=open('BAI1.inp')
n,s=map(int,fi.readline().split())
a=list(map(int,fi.readline().split()))
fi.close()
fo=open('BAI1.out','w')
l=0
r=n-1
while l<=r:
    mid=(l+r)//2
    l=mid+1
    r=mid-1
    if a[l]+a[r]==s:
        e,k=r+1,l+1
if e!=0 and k!=0:
    print(e,k)
else:
    print('NO')
fo.close()
