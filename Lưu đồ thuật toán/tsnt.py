n=int(input('n='))
for i in range(2,n+1):
    while n!=0 and n%i==0:
        print(i,end='.')
        n=n/i
