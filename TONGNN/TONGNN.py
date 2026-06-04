fi=open('TONGNN.inp')
m,n=map(int,fi.readline().split())
fi.close()
b=[]
fo=open('TONGNN.out','w')
def uscln(a,b):
    if b==0:
        return a
    return uscln(b,a%b)
def bcnn(a,b):
    return int(a*b)/uscln(a,b)
for i in range(m,n+1//2):
    for j in range(m,n+1//2):
        if uscln(i,j)==m and bcnn(i,j)==n:
            b.append(i)
            b.append(j)
            s=i
            s1=j
if len(b)>1:
    print(s+s1,file=fo)
elif len(b)==0:
    if uscln(m,n)==m and bcnn(m,n)==n:
        print(n+m,file=fo)
    else:
        print('-1',file=fo)
fo.close()
