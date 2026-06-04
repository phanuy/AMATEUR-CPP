A=list(map(int,input().split()))
n=len(A)
s=0
for i in range(0,n):
    if A[i]%2==0:
        s+=1
print(s)
