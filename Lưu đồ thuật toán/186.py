n=int(input('n='))
A=list(map(float,input().split()))
s=0
vt=0
for i in range(0,n):
    if A[i]<0:
        s=A[i]
        break
for i in range(0,n-1):
    if A[i]==s:
        vt=i+1
        print(vt)
