def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
A=list(map(int,input().split()))
n=len(A)
s=0
d=0
for i in A:
    if ktnt(i):
        d+=1
        s+=i
print(s/d)
A
