n=int(input())
a=list(map(int,input().split()))
b=[]
c=[]
d=[]
e=[]
for i in range(n):
    for j in range(i+1, n):
        if a[i] == a[j] and a[i] not in b:
            b.append(a[i])
print(b)
for i in range(n):
    for j in range(len(b)):
        if a[i]==b[j]:
            d.append(a[i])
print(d)
for i in d:
    e.append(a.count(i))
print(max(e))
