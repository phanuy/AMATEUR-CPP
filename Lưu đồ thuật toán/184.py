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
A=list(map(int,input().split()))
vt=0
for i in range(0,n):
    if ktnt(A[i]):
        vt=i+1
        print(vt)
