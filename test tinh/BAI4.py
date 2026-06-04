fi=open('BAI4.inp')
n=int(fi.readline())
b=[]
for i in range(n):
    s=fi.readline()
    s=s.strip()
    fo=open('BAI4.out','w')
    for i in s:
        if s.count(i)==1:
           b.append(i)
print(b)
for i in b:
    print(i,end='',file=fo)
fi.close()
fo.close()
