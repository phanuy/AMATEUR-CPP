def dep(a):
    d=0
    s=str(a)
    for i in s:
        d+=int(i)
    return d%10
n=int(input())
a=list(map(int,input().split()))
d=0
b=[]
for i in a:
    if dep(i)==9:
        b.append(i)
print(len(b))
