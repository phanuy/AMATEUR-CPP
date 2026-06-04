n,k=map(int,input().split())
s=0
if 0<k<n<10**19:
    for i in range(1,n):
        if i%k==0:
            s+=i
print(s)
