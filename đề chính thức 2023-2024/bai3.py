n=int(input())
x=list(map(int,input().split()))
def snt(n):
    d = 0
    for i in range(1, n + 1):
        if n % i == 0:
            d += 1
    return d
h=[]
t=[]
o=[]
for i in range(n):
    a=[]
    for j in range(1,x[i]+1):
        a.append(snt(j))
    h.append(a)
    t.append(x[i])
for i in range(n):
    d=0
    k=len(h[i])
    for j in range(len(h[i])):
        if h[i][j] == h[i][len(h[i])-1] and max(h[i])== h[i][len(h[i])-1] :
            d+=1
    if d==1:
        o.append(t[i])
if len(o)==0:
    print('No')
else:
    print(o)
