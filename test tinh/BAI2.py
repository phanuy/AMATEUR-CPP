fi=open('BAI2.inp')
u,v=map(int,fi.readline().split())
fi.close()
fo=open('BAI2.out','w')
s=((u**2)+(v**2))/4
print(round(s,2),file=fo)
fo.close()
