n,k=map(int,input().split())
a=[]
for i in range(1,n+1):
    if i%2==0:
        a.append(i)
a.reverse()
b=[]
c=[]
s=n//2
if n%2==0 and s%k==0:
    print(s)
else:
    for i in range(n//2):
        for j in a:
            if 2*i+1*j==n:
                b.append(i+j)
    for i in b:
        if i%k==0:
            c.append(i)
    print(min(c))
