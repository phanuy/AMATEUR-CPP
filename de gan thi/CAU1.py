fi=open('TGCAN.inp')
a,b,c=map(int,fi.readline().split())
fi.close()
fo=open('TGCAN.out','w')
if a>0 and b>0 and c>0:
    if a+b>c or b+c>a or a+c>b:
        if b==c:
            print(1,file=fo)
    else:
        print(0,file=fo)
    fo.close()
