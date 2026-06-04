def hv(a,b):
    n=len(a)
    c=[]
    for i in range(n+1):
        dp=[0]*(n+1)
        c.append(dp)
    for i in range(1,n+1):
        for j in range(1,n+1):
            if a[i-1]==b[j-1]:
                c[i][j]=c[i-1][j-1]
            else:
                c[i][j]=1+min(c[i-1][j],c[i][j-1])
    return c[n][n]
n=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
print(hv(a,b))
