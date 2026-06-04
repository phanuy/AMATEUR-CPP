fi=open('POWk.inp')
n,k,x=map(int,fi.readline().split())
fi.close()
d=0
n=str(n)
s=0
for i in n:
    s+=int(i)**k
    if s>x:
        d=1
fo=open('POWk.out','w')
if d==1:
    print('YES',file=fo)
else:
    print('NO',file=f0)
fo.close()
