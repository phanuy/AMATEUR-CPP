n=10**6
f=[0]*n
f[0]=1
f[1]=1
for i in range(1,n):
    f[i]=f[i-1]+f[i-2]
t=int(input())
for i in range(t):
    k=int(input())
    if k in f:
        print(0)
        print(fibo[k-1])
    else:
        print('-1')
