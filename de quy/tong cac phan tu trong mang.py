def gt(a,n):
    if n==0:
        return 0
    else:
        return a[n-1]+gt(a,n-1)
n=int(input())
a=list(map(int,input().split()))
print(gt(a,n))
