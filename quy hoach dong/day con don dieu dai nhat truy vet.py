n=int(input())
a=list(map(int,input().split()))
a[:0]=[0]
f=[0]*(n+1)
t=[0]*(n+1)
for i in range(1,n+1):
    for j in range(1,i):
        if a[i]>a[j] and f[i]<f[j]+1:
            f[i]=f[j]+1
            t[i]=j
k=[]
csm=f.index(max(f))
while t[csm]:
    k.append(a[csm])
    csm=t[csm]
k.append(a[csm])
k=sorted(k)
print(k)
