n=int(input())
a=list(map(int,input().split()))
d=0
d1=0
for i in a:
    if i>0:
        d+=1
    if i<0:
        d1+=1
print(d)
print(d1)
