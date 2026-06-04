fi=open('xau.inp')
ch=fi.readline().strip()
s=fi.read()
fi.close()
s+=' '
d=0
ma=0
fo=open('xau.out','w')
for i in range(len(s)):
    if s[i]==ch:
        d+=1
    else:
        if ma<d:
            ma=d
            d=0
print(ma,file=fo)
fo.close()
