n=int(input('n='))
while n!=0:
    i=n%10
    n=n//10
    for i in range(32,n):
        if n<i:
            print(i)
        
