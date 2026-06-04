fi=open('Bai3.inp')
s=fi.read()
fi.close()
t=0
for i in s:
    if '0'<=i<='9':
        t+=int(i)**3
fo=open('Bai3.out','w')
print(t,file=fo)
fo.close()
