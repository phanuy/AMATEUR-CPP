n,d=map(int,input().split())
a=list(map(int,input().split()))
l=0
for i in range(1,n):
    while a[i-1]>=a[i]:
        a[i]+=d
        l+=1
print(l)
