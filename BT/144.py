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
A=list(map(int,input().split()))
for i in range(0,n):
    if ktnt(A[i]):
        print(A[i])
        d+=1
        break
if d==0:
    print('-1')
    
        
