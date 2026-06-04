a=list(map(int,input().split()))
m=len(a)
b=[]
for i in a:
    if i>0:
        b.append(i)
n=len(b)
c=[0]*n
mx=0
vt=0
for i in range(1,n):
    if b[i-1]<b[i]:
        c[i]=c[i-1]+1
    if c[i]>mx:
        mx=b[i]
        vt=i
for i in range(vt-mx,vt+1):
    print(b[i],end=' ')
