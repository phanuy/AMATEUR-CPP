n=int(input())
c=list(map(int,input().split()))
c[:0]=[0]
f=[0]*(n+1)
t=[0]*(n+1)
f[1]=1
for i in range(1,n+1):
    for j in range(1,i):
        if c[i]>c[j] and c[i]%2==0 and c[j]%2==0 and f[i]<f[j]+1:
            f[i]=f[j]+1
            t[i]=j
k=[]
print(max(f))
csm=f.index(max(f))
while t[csm]:
    k.append(c[csm])
    csm=t[csm]
k.append(c[csm])
k=sorted(k)
print(k)
