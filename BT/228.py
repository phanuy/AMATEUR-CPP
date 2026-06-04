A=list(map(int,input().split()))
n=len(A)
ma=0
d=0
B=[]
for i in range(0,n-1):
    if A[i]>0 and A[i+1]>0:
        if abs(A[i+1])>abs(A[i]):
            d+=1
    elif A[i]<0 and A[i+1]<0:
        if abs(A[i+1])>abs(A[i]):
            d+=1
if d!=0:
    d+=1
print(d)
