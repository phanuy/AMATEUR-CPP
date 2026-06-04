a=list(map(int,input().split()))
b=[]
n=len(a)
d=0
for i in a:
    for j in b:
        if i==j:
            d+=1
            break
    if d==0:
        b.append(i)
    d=0
print(b)
