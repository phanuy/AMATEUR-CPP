A=list(map(int,input().split()))
d=False
n=len(A)
for i in range(0,n-1):
    if A[i]>A[i+1]:
        d=True
        break
if d==False:
    print('True')
else:
    print('False')
