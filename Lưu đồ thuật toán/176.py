n=int(input('n='))
A=list(map(float,input().split()))
for i in range(0,n):
    if A[i]<0:
        print(A[i],end=' ')
