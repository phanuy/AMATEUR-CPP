fi=open('xau.inp')
s=fi.read()
fi.close()
kk1='469'
kk2='8'
d=0
for i in s:
    if i in kk1:
        d+=1
    if i in kk2:
        d+=2
fo=open('xau.out','w')
print(d,file=fo)
fo.close()
