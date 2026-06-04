n=int(input('n='))
x=int(input('x='))
A=list(map(int,input().split()))
ma=A[0]
d=0
for i in range(n-1,-1,-1):
    s=A[i]-x
    if s>ma:
        ma=s
        d+=1
        print(A[i])
if d==0:
    print('1')
