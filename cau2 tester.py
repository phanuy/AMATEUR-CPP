fi=open('cau2.inp')
n,Q = map(int,fi.readline().split())
A = list(map(int,fi.readline().split()))
fi.close()
fo=open('cau2.out')
for i in range(Q):
    l,r,v=map(int,fi.readline().split())
    for i in range(l-1,r):
        A[i]+=v
print(' '.join(map(str, A)),file=fo)
fo.close()
