fi=open('Bai4.inp')
k=int(fi.readline())
s=fi.readline()
s=s.replace('\n','')
l=len(s)
mi=s[0]
vt=0
for i in range(1,k+1):
    if s[i]>mi:
        mi=s[i]
        vt=i
s=s[vt:]
mi1=s[1]
vt1=0
k1=k-vt
while len(s)>l-k:
    for i in range(1,k1+1):
        if s[i]>mi1:
            mi1=s[i]
    for i in range(1,k1+1):
        if s[i]<mi:
            s=s[:i]+s[i+1:]
            k1=k1-i
print(s)
