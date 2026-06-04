n=int(input())
a=list(map(int,input().split()))
a[:0]=[0]
dp=[0]*(n+1)
t=[0]*(n+1)
for i in range(1,n+1):
    for j in range(i):
        if a[i]>a[j] and dp[i]<dp[j]+1:
            dp[i]=dp[j]+1
            t[i]=j
k=[]
csm=dp.index(max(dp))
while t[csm]:
    k.append(a[csm])
    csm=t[csm]
k.append(a[csm])
k=sorted(k)
print(k)
            
