n=int(input ('n='))
b=[]
vt=0
kt=[]
temp=''
vt1=[]
hc=[]
for i in range(n):
    a=str(input())
    b.append(a)
for i in b:
    for j in range(0,len(i)):
        if '0'<=i[j]<='9':
            vt=int(i[j])
            vt1.append(vt)
for i in range(0,len(b)):
    kt.append(b[i][vt1[i]-1])
print(kt)
