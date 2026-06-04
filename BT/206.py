A=list(map(float,input().split()))
n=len(A)
s=0
for i in range(0,n-1):
    if A[i]>A[i+1]:
        s+=A[i]
    elif A[i]>A[i+1] and A[i]>A[i-1]:
        s+=A[i]
    for i in range(n-1,-1,-1):
        if A[i]>A[i-1]:
            break
            s+=A[i]
print(s)
