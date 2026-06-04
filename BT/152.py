def kthh(a):
    sa=0
    for i in range(1,a):
        if a%i==0:
            sa+=i
    if sa==a:
        return True
    else:
        return False
n=int(input('n='))
A=list(map(int,input().split()))
B=[]
d=0
for i in A:
    if kthh(i):
        d+=1
        B.append(i)
if d==0:
    print('-1')
else:
    print(min(B))
        
