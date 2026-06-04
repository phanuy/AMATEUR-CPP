n=int(input('n='))
A=list(map(float,input().split()))
s=0
vt=0
ma=A[0]
B=[]
for i in range(0,n):
    if (A[i]//10)%2==0:
        print(round(A[i]))
