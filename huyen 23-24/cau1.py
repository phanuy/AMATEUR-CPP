n,l,m=map(int,input().split())
a=list(map(int,input().split()))
b=[]
if n<=10**5 and l<=10**9 and m<=10**9:
    for i in range(len(a)):
        if a[i]>m and a[i]<=l+m:
            b.append(a[i])
    print(len(b))
