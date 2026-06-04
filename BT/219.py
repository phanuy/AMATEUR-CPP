A=list(map(int,input().split()))
x=int(input())
n=len(A)
d=0
for i in range(0,n):
    if x==A[i]:
        d+=1
print(d)
