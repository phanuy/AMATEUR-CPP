A=list(map(int,input().split()))
n=len(A)
d=d1=0
for i in range(0,n):
    if A[i]%2==0:
        d+=1
    else:
        d1+=1
if d>d1:
    print('-1')
elif d==d1:
    print('0')
else:
    print('1')
