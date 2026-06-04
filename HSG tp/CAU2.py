a=list(map(int,input().split()))
n=len(a)
s=0
ma=0
if len(a)==8:
    for i in range(n-3):
        b=a[i:i+4]
        c=sum(b)
        if c>ma:
            ma=c
print(ma)
