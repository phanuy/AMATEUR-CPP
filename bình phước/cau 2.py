a,b,c=map(int,input().split())
d=0
l=[]
for i in range(b+1):
    if 1<=a<=i<=b:
        if i%c!=0:
            l.append(i)
print(l)
print(len(l))
