import math
fi=open('MATMA.inp')
t=int(fi.readline())
fo=open('MATMA.out','w')
for i in range(t):
    n=int(fi.readline())
    if type(math.sqrt(n))==int or n%2==0:
        print('10',file=fo)
    else:
        print('4',file=fo)
fi.close()

fo.close()
