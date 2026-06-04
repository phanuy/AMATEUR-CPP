A=list(map(float,input().split()))
n=len(A)
s=1
d=0
b=0
for i in A:
    if i>0:
        d+=1
        s*=i
        print(s)
