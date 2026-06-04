n=int(input())
a=list(map(int,input().split()))
f=[0]*n
f[0]=1
for i in range(1,n):
    ma=0
    for j in range(i):
        if a[j]<a[i]:
            if f[j]>ma:
                ma=f[j]
    f[i]=ma+1
print(max(f))
