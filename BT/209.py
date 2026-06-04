A=list(map(int,input().split()))
n=len(A)
s=0
for i in range(0,n):
    if abs(A[i]):
        s+=i
print(s)
