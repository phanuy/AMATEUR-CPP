a=[]
n=int(input('Nhap n = '))
for i in range(n):
    b=[]
    for j in range(n):
        x=int(input('a['+str(i+1)+','+str(j+1)+']='))
        b.append(x)
    a.append(b)
for i in range(n):
    for j in range(n):
        print(a[i][j],end=' ')
    print()
c=[]
s=[]
t=0
d=False
for i in range(n):
    for j in range(n):
        if i==j:
            c.append(a[i][j])
            s.append(a[i][j])
s.sort()
for i in c:
    for j in s:
        if i==j:
            d=True
        else:
            d=False
print(d)
