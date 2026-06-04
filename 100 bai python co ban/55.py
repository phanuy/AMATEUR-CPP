n=int(input('n='))
A=list(map(int,input().split()))
d=False
for i in range(0,n-1):
    if A[i]==A[i+1]:
        d=True
    else:
        d=False
        break
if d==True:
    print('True')
else:
    print('False')
