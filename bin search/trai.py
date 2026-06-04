n,k=map(int,input().split())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
def tim(a,k):
    l=0
    r=n-1
    kq=0
    while l<=r:
        mid=(l+r)//2
        if a[mid]<=k:
            kq=mid+1
            l=mid+1
        else:
            r=mid-1
    return kq
for i in b:
    print(tim(a,i))
