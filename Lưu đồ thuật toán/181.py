n=int(input('n='))
A=list(map(float,input().split()))
for i in range(0,n):
    if A[i]%2==0:
        if A[i+1]%2==0 or A[i-1]%2==0:
            print(A[i])
