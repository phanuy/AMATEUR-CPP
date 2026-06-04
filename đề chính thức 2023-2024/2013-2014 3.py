n,m=map(int,input().split())
a=[]
for i in range(1,n+1):
    a.append(i)
s=0
while len(a)>1:
    s=(s+m-1)%len(a)
    a.pop(s)
print(a[0])
