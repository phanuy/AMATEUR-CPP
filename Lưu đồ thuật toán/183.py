n=int(input('n='))
A=list(map(int,input().split()))
ma=0
vt=0
for i in range(0,n):
    if A[i]>ma:
        ma=A[i]
        vt=i+1
print(vt)

