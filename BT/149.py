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
d=0
A=list(map(int,input().split()))
for i in range(n-1,-1,-1):
    if kthh(A[i]):
        print(A[i])
        d+=1
        break
if d==0:
    print('-1')
    
        
