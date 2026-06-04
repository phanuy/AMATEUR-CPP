fi=open('xau.inp')
s=fi.read()
fi.close()
s1='0123456789'
for i in s:
    if i not in s1:
        s=s.replace(i,'')
fo=open('xau.out','w')
print(s,file=fo)
fo.close()
