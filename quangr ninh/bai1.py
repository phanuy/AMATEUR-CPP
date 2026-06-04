n=int(input())
mi=9
for i in range(1,n):
    for j in range(n-1,-1,-1):
        if i<=j and i*j==n and j-i<mi:
            mi=j-i
            print(i,j)
