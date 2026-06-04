fi=open('SOLE.inp')
a,b=map(int,fi.readline().split())
fi.close()
if a<b and 1<=a<=b<=10**9:
    d=0
    s=0
    for i in range(a,b+1):
        j=i%10
        n=i//10
        s=j+n
        if s%2!=0:
            d+=1
fo=open('SOLE.out','w')
print(d,file=fo)
fo.close()
