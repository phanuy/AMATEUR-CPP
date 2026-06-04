a=list(map(int,input().split()))
b=list(map(int,input().split()))
n=len(a)
s=0
d=0
c=0
for i in a:
    s+=1
for j in a:
    for k in b:
        if k==j:
            d+=1
            if d==s:
                c+=1
                d=0
print(c)
                
