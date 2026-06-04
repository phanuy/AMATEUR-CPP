n=int(input())
a=[]
for i in range(n):
    k=list(map(int,input().split()))
    a.append(k)
b=[]
for i in a:
    for j in i:
        b.append(j)
b.sort()
c=[]
s=0
for i in a:
    d=[]
    for j in i:
        d.append(b[s])
        s+=1
    c.append(d)
print(n)
for e in c:
    for j in e:
        print(j,end=' ')
    print()
