n=int(input())
A=list(map(int,input().split()))
d=0
b=set(A)
if 1<=n<=5000:
    for i in range(n):
        for j in range(i+1,n):
            if A[i]+A[j] in b:
                if A[i]>0 and A[j]>0:
                    d+=1
print(d)
