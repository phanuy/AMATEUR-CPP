n=int(input())
a=[]
b=[]
for i in range(1,n+1):
    a.append(i**2)
for i in a:
    if i<=n:
        b.append(i)
print(sum(b))
