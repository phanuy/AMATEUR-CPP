a=int(input('a='))
b=int(input('b='))
A=list(map(int,input().split()))
mi=A[0]
for i in range(a,b):
    if A[i]<mi:
        mi=A[i]
print(mi)
