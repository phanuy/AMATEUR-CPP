fi=open('DEMSO.inp')
n=int(fi.readline())
A=list(map(int,fi.readline().split()))
fi.close()
d=0
if n<=10**6:
    for i in A:
        if i%3==0 and i%9!=0:
            d+=1
fo=open('DEMSO.out','w')
fo.write(str(d))
fo.close()
