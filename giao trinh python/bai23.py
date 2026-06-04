n=int(input())
a=list(map(int,input().split()))
b=[]
c=[]
for i in a:
    if i<0:
        b.append(i)
for i in a:
    if i>0:
        c.append(i)
for i in a:
    if i==0:
        b.append(0)
d=[]
d=b+c
for i in d:
    print(i,end=' ')
