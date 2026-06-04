n=int(input())
mod=100006
f=[0]*mod
f[0]=1
f[1]=1
for i in range(1,n+1):
    f[i]=f[i-1]+f[i-2]
print(f[n])
