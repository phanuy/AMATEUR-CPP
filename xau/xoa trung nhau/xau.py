fi=open('xau.inp')
s=fi.read()
fi.close()
for i in s:
    if i*2 in s:
        s=s.replace(i*2,i)
fo=open('xau.out','w')
print(s,file=fo)
fo.close()
