n=int(input())
s=0
if 0<n<=10**16:
    for i in range(1,n+1):
        if n%i==0:
            s+=i
    print(s)
