fi=open('dongho.inp')
fo=open('dongho.out','w')
m,n=map(int,fi.readline().split())
s=n+m
if s<60:
    fo.write(str(s))
else:
    fo.write(str(s-60))
fi.close()
fo.close()
