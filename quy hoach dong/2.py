def dondieu(a):
    n=len(a)
    dp=[1]*n
    for i in range(1,n):
        for j in range(i):
            if a[i]<a[j]:
                dp[i]=max(dp[i],dp[j]+1)
    ma=max(dp)
    c=dp.index(max(dp))
    b=[a[c]]
    for i in range(c-1,-1,-1):
        if a[i]>b[-1]:
            b.append(a[i])
    b.reverse()
    return b
n=int(input())
a=list(map(int,input().split()))
print(dondieu(a))


