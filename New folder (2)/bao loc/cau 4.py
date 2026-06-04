def dx(a):
    n=len(a)
    d=0
    c=[]
    dp = [[0] * (n+ 1) for i in range(n + 1)]
    for i in range(1,n+1):
        for j in range(i+1,n+1):
            if a[i-1]==a[j-1]:
                dp[i][j] = dp[i-1][j-1]+1
                if dp[i][j] > d:
                    d = dp[i][j]
                    c = [a[i-d:i+2]]
                elif dp[i][j] == d:
                    c.append(a[i-d:i+2])

    return c
n=int(input())
a=list(map(int,input().split()))
b=dx(a)
d=[]
if b==[]:
    print(-1)
else:
    for i in b:
        print(' '.join(str(j) for j in i))
