n=int(input())
a=list(map(int,input().split()))
f=[1]*n
for i in range(n):
    for j in range(i):
        if a[j]<a[i]:
            print(f[i])
            f[i]=max(f[i],f[j]+1)
print(max(f))
