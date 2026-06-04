a=list(map(int,input().split()))
n=len(a)
b=[0]*n
b[0]=1
mx=0
vt=0
c=[]
for i in a:
    if i<0:
        c.append(i)
for i in range(1,len(c)):
    if c[i-1]>c[i]:
        c[i]=c[i-1]+1
    if c[i]>mx:
        mx=c[i]
        vt=i
for i in range(vt-mx,vt+1):
    print(c[i],end=' ')
