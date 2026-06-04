A=list(map(float,input().split()))
n=len(A)
s=0
for i in range(0,n-1):
    if A[i]>abs(A[i+1]):
        s+=A[i]
print(s)
