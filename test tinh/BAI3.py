fi=open('BAI3.inp')
a,b=map(int,fi.readline().split())
fi.close()
e=0
k=0
fo=open('BAI3.out','w')
for i in range(a):
    for j in range(a):
        if i+j==a and (i*2)+(j*4)==b:
            e,k=i,j
if e!=0 and k!=0:
    print(e,k,file=fo)
else:
    print('-1',file=fo)
fo.close()
