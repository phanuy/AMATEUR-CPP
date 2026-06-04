n=int(input('n='))
A=list(map(int,input().split()))
k=int(input())
a=[0]*len(A)
for i in range(1,n):
    if A[i]>A[i-1]:
        if A[i]%k==0:
            a[i]=a[i-1]+1
ma=0
for i in range(1,len(a)):
    if a[i]>ma:
        ma=a[i]
        vt=i
for k in range(vt-ma+1,vt+1):
    print(a[k],a[k-1])
