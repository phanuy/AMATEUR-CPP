fi=open('BIGNUM.inp')
s=fi.readline()
k=int(fi.readline())
fi.close()
fo=open('BIGNUM.out','w')
import re
m=re.findall(r'\d+',s)
d=0
kq=[]
kq1=[]
if len(m)==1:
    for i in m:
        print(i,end='',file=fo)
    fo.close()
else:
    for i in m:
        kq.append(max(i))
        if len(i)>=k:
            kq1.append(int(i))
    d1=''
    d1+=str(kq1[0])
    su=[]
    for i in range(len(d1)):
        for j in range(i+1,len(d1)):
            d2=d1[i:j]
            if len(d2)==k:
                su.append(d2)
    ss=max(su)
    final=''
    for i in kq:
        final+=str(i)
        d+=1
        if d==k:
            break
    if int(ss)>int(final):
        print(ss,file=fo)
    else:
        print(final,file=fo)
    fo.close()
