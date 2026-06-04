A=list(map(float,input().split()))
n=len(A)
s=0
for i in range(0,n):
    if A[i]>A[i-1]:
        s+=A[i]
print(s)
