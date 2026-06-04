n=int(input('n='))
A=list(map(float,input().split()))
s=0
vt=0
ma=A[0]
B=[]
for i in range(0,n):
    if A[i]%2==0:
        B.append(A[i])
        if A[i]==max(B):
            ma=A[i]
for i in range(0,n):
    if A[i]==ma:
        vt=i+1
        print(vt)
