
fi=open('Bai1.inp')
n=int(fi.readline())
fi.close()
def timso(n):
    s=0
    while n!=0:
        i=n%10
        n=n//10
        s+=i
    return s
d=timso(n)
s=0
b=[]
fo=open('Bai1.out','w')
if 0<n<10**30:
    for i in range(1,n):
        if i*d==n:
            print(i,file=fo)
            b.append(i)
        else:
            s=1
if len(b)==0:
    print('-1',file=fo)
fo.close()
