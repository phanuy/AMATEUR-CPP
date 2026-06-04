n=int(input('n='))
A=list(map(float,input().split()))
for i in range(0,n):
    if A[i]<0 and A[i+1]>0 or A[i-1]<0 and A[i]>0:
            print(A[i])
