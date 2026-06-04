def ktnt(n):
    d=0
    for i in range(1,n):
        if n%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
fi=open('Bai2.inp')
k=int(fi.readline())
fi.close()
a=[]
d=0
if 2<k<10**9:
    for i in range(1,k):
        if ktnt(i):
            a.append(i)
    for p in a:
        q=k-p
        if ktnt(q) and p<=q:
            d+=1
fo=open('Bai2.out','w')
print(d,file=fo)
fo.close()
