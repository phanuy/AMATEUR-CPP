def kthh(a):
    sa=0
    for i in range(1,a):
        if a%i==0:
            sa+=i
    if sa==a:
        return True
    else:
        return False
A=list(map(int,input().split()))
n=len(A)
d=d1=0
for i in A:
    if kthh(i):
        d+=1
print(d)
