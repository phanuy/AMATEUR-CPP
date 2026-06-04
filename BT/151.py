def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
n=int(input('n='))
d=0
ma=0
B=[]
A=list(map(int,input().split()))
for i in A:
    if ktnt(i):
        d+=1
        B.append(i)
if d==0:
    print('-1')
else:
    print(max(B))
        
