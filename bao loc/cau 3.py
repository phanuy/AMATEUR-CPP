n,k=list(map(int,input().split()))
b=[]
if 0<n and k<=10**19:
    for j in range(1,n+1):
        for i in range(j+1,n):
            if (i+j)%k==0 and i*2+j==n:
                b.append(i+j)
                print(i,j)
print(min(b))
