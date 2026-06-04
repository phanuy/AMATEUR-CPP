fi=open('DEMCHUSO.inp')
s=fi.read()
fi.close()
d=0
for i in s:
    if '0'<=i<='9':
        d+=1
fo=open('DEMCHUSO.out','w')
print(d,file=fo)
fo.close()
