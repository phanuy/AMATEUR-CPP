fi=open('Bai1.inp')
s=fi.read()
fi.close()
t=0
for i in s:
    if '0'<=i<='9':
        t+=int(i)
fo=open('Bai1.out','w')
print(t,file=fo)
fo.close()
