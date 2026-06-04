fi=open('DODAI.inp')
s=str(fi.readline())
fi.close()
s1=s.split()
fo=open('DODAI.out','w')
for i in s1:
    print(len(i),end=' ',file=fo)
fo.close()
