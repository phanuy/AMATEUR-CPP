def lonnhat(a):
    hang=len(a)
    cot=len(a[0])
    dp=[[0]*cot for i in range(hang)]
    dp[0][0]=a[0][0]
    for i in range(1,hang):
        dp[i][0]=dp[i-1][0]+a[i][0]
    for j in range(1,cot):
        dp[0][j]=dp[0][j-1]+a[0][j]
    for i in range(1,hang):
        for j in range(1,cot):
            dp[i][j]=max(dp[i-1][j],dp[i][j-1])+a[i][j]
    return dp[hang-1][cot-1]
m,n=map(int,input().split())
a=[]
for i in range(m):
    k=list(map(int,input().split()))
    a.append(k)
A=(lonnhat(a))
print(A)
