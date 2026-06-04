A=list(map(float,input().split()))
x=int(input())
n=len(A)
s=0
d=0
b=0
for i in A:
    if i>x:
        d+=1
        s+=i
print(s/d)
