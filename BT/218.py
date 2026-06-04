def doixung(n):
    s=0
    m=n
    while n!=0:
        i=n%10
        n=n//10
        s=s*10+i
    if s==m:
        return True
    else:
        return False
A=list(map(int,input().split()))
n=len(A)
s=0
for i in range(0,n):
    if doixung(A[i]):
        s+=1
print(s)
