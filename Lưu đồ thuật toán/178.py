x=int(input('x='))
y=int(input('y='))
A=list(map(float,input().split()))
for i in range(x-1,y):
    if A[i]%2==0:
        print(A[i],end=' ')
