n=int(input())
maxn=1000006
f=[0]*maxn
f[0]=1
for i in range(1,n+1):
    for j in range(1,7):
        if j<=i:
            f[i]=(f[i-1]+f[i-j])%maxn
print(f[n])
