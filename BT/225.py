A=list(map(int,input().split()))
n=len(A)
ma=0
d=0
B=[]
for i in range(0,n):
    if A[i]>ma:
        B.append(A[i])
s=max(B)
for i in range(0,n):
    if A[i]==s:
        d+=1
print(d)
