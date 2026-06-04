A=list(map(int,input().split()))
n=len(A)
d=d1=0
for i in range(0,n-1):
  if A[i-1]==A[i+1]:
    if A[i]>A[i-1] and A[i]>A[i+1]:
        d+=1
    elif A[i]<A[i-1] and A[i]<A[i+1]:
        d1+=1
print(d,'Phan tu lon hon')
print(d1,'Phan tu nho hon')
            
