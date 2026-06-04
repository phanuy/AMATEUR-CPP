import math
n=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))
if n>0:
    for i in range(len(A)):
        print(math.gcd(A[i],B[i]),end=' ')
