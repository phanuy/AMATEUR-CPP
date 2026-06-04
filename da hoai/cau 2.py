n=int(input())
a=list(map(int,input().split()))
m=int(input())
b=list(map(int,input().split()))
c=[]
e=[]
d=0
for i in a:
    if i not in c and i  not in b:
        c.append(i)
for j in b:
    if j not in c and j not in a:
        c.append(j)
c.sort()
for i in c:
    d+=1
    e.append(i)
print(d)
for i in e:
    print(i,end=' ')
