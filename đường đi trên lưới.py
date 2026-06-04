a=[]
n=int(input())
for i in range(n):
    k=input().strip()
    a.append(k)
f=[[0]*(n+1) for i in range(n+1)]
f[1][1]=1
for i in range(n):
    for j in range(n):
        if a[i][j]!='*':
            if i>=1 and j>=1:
                f[i][j]=f[i-1][j]+f[i][j-1]
print(f[n-1][n-1])
            
