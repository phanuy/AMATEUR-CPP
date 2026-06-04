fi=open('MEET.inp')
n,a,b=map(int,fi.readline().split())
fi.close()
fo=open('MEET.out','w')
d=0
for i in range(1,a+2,a):
    for j in range(n,0,(b)*-1):
        if i==j:
            d=1
if d==1:
    print('1',file=fo)
else:
    print('-1',file=fo)
fo.close()
