A=list(map(float,input().split()))
n=len(A)
s=0
d=0
b=0
for i in A:
    if i>0:
        d+=1
        s=s+i
print(s/d)
