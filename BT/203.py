A=list(map(float,input().split()))
n=len(A)
s=0
for i in range(0,n):
    if (A[i]//10)%10==5:
        s+=A[i]
print(s)
