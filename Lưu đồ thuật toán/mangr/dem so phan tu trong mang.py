n=int(input('nhap n:'))
A=list(map(int,input().split()))
print(len(A))
s=0
for i in range(0,n):
    s+=A[i]
print(s)
    
    
