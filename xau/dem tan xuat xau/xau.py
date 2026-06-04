fi=open('xau.inp')
s=fi.read()
fi.close()
m1=[]
m2=[]
fo=open('xau.out','w')
for i in range(0,len(s)):
    if s[i] not in m1:
        m1.append(s[i])
        d=1
        for j in range(i+1,len(s)):
            if s[j]==s[i]:
                d+=1
        m2.append(d)
for i in range(0,len(m1)):
    print(m1[i],m2[i],file=fo)
fo.close()
