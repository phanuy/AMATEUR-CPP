n=int(input('n='))
A=list(map(int,input().split()))
s=0
for i in range(0,n):
    s+=A[i]/len(A)
print(s)
