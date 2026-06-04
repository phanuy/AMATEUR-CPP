def kq(a):
    n=len(a)
    if n==1:
        return 'YES'
    else:
        if a[0]==0:
            if a.count(0)==1 and a.count(1)==0:
                return 'YES'
        if a[0]==0 and a[1]==1:
            if a.count(0)==1 and a.count(1)==1:
                return 'YES'
        if a[0]==1:
            if a.count(1)==1 and a.count(0)==0:
                return 'YES'
        elif a.count(0)==0 and a.count(1)==0:
            return 'YES'
    return 'NO'
fi=open('SORT.inp')
t=int(fi.readline())
fo=open('SORT.out','w')
for i in range(t):
    n=int(fi.readline())
    a=list(map(int,fi.readline().split()))
    print(kq(a),file=fo)
fi.close()
fo.close()
