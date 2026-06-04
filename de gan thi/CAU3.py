def smm(n,k):
    s=str(n)
    s1=0
    for i in s:
        s1+=int(i)
    if s1%k!=0:
        return False
    return True
fi=open('LKSMM.inp')
n,k=map(int,fi.readline().split())
a=list(map(int,fi.readline().split()))
fi.close()
fo=open('LKSMM.out','w')
b=[]
d=0
for i in a:
    if smm(i,k):
        d+=1
        b.append(i)
if d==0:
    print(d,file=fo)
else:
    print(d,file=fo)
    for i in b:
        print(i,file=fo)
fo.close()
