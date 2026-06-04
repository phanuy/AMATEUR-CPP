n,d,m=map(int,input().split())
a=list(map(int,input().split()))
s=int(d)
s1=int(m)
d=0
for i in a:
    if i%s==0 or i%s1==0:
        d+=1
print(d)
