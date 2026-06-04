
n,k=map(int,input().split())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
def tim(a,k):
    l=0
    r=n-1
    kq=n
    while l<=r:
        mid=(l+r)//2
        if a[mid]<k:
            l=mid+1
        else:
            kq=mid
            r=mid-1
    return kq
for i in b:
    s=tim(a,i)
    if s==len(a):
        print(n+1)
    else:
        print(s+1)