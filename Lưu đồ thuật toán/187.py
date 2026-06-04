n=int(input('n='))
A=list(map(float,input().split()))
s=0
vt=0
mi=n%10
B=[]
for i in range(0,n):
    if A[i]>0:
        B.append(i)
        if A[i]==min(B):
            mi=A[i]
for i in range(0,n):
    if A[i]==mi:
        vt=i+1
        print(vt)
