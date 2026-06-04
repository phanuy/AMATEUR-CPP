n=int(input())
a=[]
for i in range(n):
    k=list(map(int,input().split()))
    a.append(k)
s=s1=s2=0
d=0
c=[]
for i in range(n):
    for j in range(n):
        s+=a[i][j]
for i in range(n):
    for j in range(n):
        if i==j:
            s1+=a[i][j]
for i in range(n):
    for j in range(n):
        if i+j==n-1:
            s2+=a[i][j]
            c.append(a[i][j])
d=s1+s2
b=[]
for i in range(n):
    for j in range(n):
        if i+1<n-j:
            b.append(a[i][j])
print(s)
print(d)
print(sum(b+c))
