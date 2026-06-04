fi=open('Bai2.inp')
s=fi.read()
fi.close()
def binhphuong(s):
    t=0
    for i in s:
        if '0'<=i<='9':
            t+=int(i)**2
    return t
print(binhphuong('1234'))
