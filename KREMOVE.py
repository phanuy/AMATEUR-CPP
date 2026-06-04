n,k=map(int,input().split())
a=list(map(int,input().split()))
a.sort()
a.reverse()
print(a)
a=a[k:n+1]
print(a)
ma=0
mi=a[0]
for i in a:
    for j in a:
        s=i-j
        if s>=0:
            if s>ma:
                ma=s
            if s<mi:
                mi=s
print(ma+mi)
