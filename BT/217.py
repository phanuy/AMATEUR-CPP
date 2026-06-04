A=list(map(int,input().split()))
n=len(A)
d=0
for i in range(0,n):
    if A[i]>0 and A[i]%7==0:
        d+=1
print(d)
