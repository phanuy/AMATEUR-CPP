fi=open('Bai3.inp')
fo=open('Bai3.out','w')
s=fi.readline()
so='0123456789'
a=''
m=[]
for i in range(1,len(s)-1):
    if s[i] in so:
        m.append(s)
        if s[i]<s[i+1] or s[i-1]<s[i]:
            a+=s[i]
print(a,file=fo)
fi.close()
fo.close()
