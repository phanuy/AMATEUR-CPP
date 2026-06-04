fi=open('Bai4.inp')
s=fi.readline()
n=int(fi.readline())
fi.close()
def binhphuong(s):
    t=0
    for i in s:
        if '0'<=i<='9':
            t+=int(i)**2
    return t
a=[]
a.append(int(s))
for i in range(1,n):
    a.append(binhphuong(str(a[i-1])))
print(a)
