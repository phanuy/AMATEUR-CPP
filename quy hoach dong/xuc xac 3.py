n,s=map(int,input().split())
a=list(map(int,input().split()))
f=[0]*100
f[0]=1
for i in range(1,n):
    for j in range(1,s+1):
        if j<=i:
            f[i]=f[i]+f[a[i]-s]
print(f[n])
