m, n = map(int, input().split())
a = []
for i in range(m):
    k = list(map(int, input().split()))
    a.append(k)
s=[min(a[i]) for i in range(m)]
s1=[max(a[j][i] for j in range(n)) for i in range(m)]
l=[]
d=0
c=0
for i in range(m):
    for j in range(n):
        if a[i][j]==s[i] and a[i][j]==s1[j]:
            l.append(a[i][j])
            d=i+1
            c=j+1
if len(l)>0:
    print(d,c)
else:
    print('khong co')
