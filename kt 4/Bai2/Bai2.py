fi=open('Bai2.inp')
s=fi.read()
fi.close()
d=0
a=[]
for i in s:
    if '0'<=i<='9':
        d+=1
        a.append(i)
a.sort()
a.reverse()
fo=open('Bai2.out','w')
if d>0:
    for i in a:
        print(i,end='',file=fo)
elif d==0:
    print('khong',file=fo)
fo.close()
