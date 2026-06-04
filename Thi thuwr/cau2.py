n=int(input())
a=list(map(int,input().split()))
b=[]
c=[]
ma=0
for i in range(n):
    for j in range(i+1,n):
        if a[i]==a[j] and a[i] not in b:
            b.append(a[i])
for i in b:
    c.append(a.count(i))
for i in b:
    if a.count(i)>ma:
        ma=i
print(ma,max(c))
