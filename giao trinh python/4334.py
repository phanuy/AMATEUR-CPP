n,s=map(int,input().split())
a=list(map(int,input().split()))
dp=[0]*(s+1)
tr=[0]*(s+1)
dp[0]=1
d=0
for i in range(n):
    for j in range(s,a[i]-1,-1):
        if dp[j-a[i]]==1:
            d+=1
            dp[j]=1
            tr[j]=j-a[i]
j=s
re=[]
while j>0:
    re.append(j-tr[j])
    j=tr[j]
print(d)
print(dp[s])
print(re)
