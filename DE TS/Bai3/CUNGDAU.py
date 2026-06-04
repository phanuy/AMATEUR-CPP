fi=open('CUNGDAU.inp')
n=int(fi.readline())
a=list(map(int,fi.readline().split()))
b=[0]*n
mx=0
vt=0
for i in range(1,n):
    if a[i]*a[i-1]>0:
        if a[i]<a[i-1]:
            b[i]=b[i-1]+1
        if b[i]>mx:
            mx=b[i]
            vt=i
fo=open('CUNGDAU.out','w')
for i in range(vt-mx,vt+1):
    print(a[i],end=' ',file=fo)
fo.close()
