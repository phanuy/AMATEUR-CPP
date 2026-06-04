fi=open('xau.inp')
k=fi.readline().strip()
n=fi.read()
fi.close()
m=len(n)
s=int(k)
ma=0
vt=0
for i in range(0,m-s+1):
    if int(n[i])>int(ma):
        vt=i
        ma=n[vt-1:]
        vt=i
n=n[vt:]
print(n)
print(ma)
