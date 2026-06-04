n=int(input())
a=list(map(int,input().split()))
b=[]
d=0
for i in a:
    b.append(i)
b.reverse()
l=[]
for i in range(n):
    if a[i]==b[i]:
        l.append(a[i])
if len(l)==n:
    print('Yes')
else:
    print('No')
