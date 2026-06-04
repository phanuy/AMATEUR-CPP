def dem(a,m):
    d=0
    n=len(a)
    t=0
    s=0
    for i in range(n):
        s+=a[i]
        while  s>m and t<=i:
            s-=a[t]
            t+=1
        if s==m:
            d+=1
    return d
a=list(map(int,input().split()))
k=int(input())
print(dem(a,k))
