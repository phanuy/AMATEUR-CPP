n=int(input('n='))
A=list(map(float,input().split()))
for i in range(0,n-1):
    if A[i]>A[i+1] and A[i]>A[i-1]:
            print(A[i])
