n=int(input('n='))
i=2;d=0;ma=0
while n%i==0:
    i+=1
if i==n:
    print(n)
else:
    i=n+1
    k=2
    f=False
    while not f:
        while i%k!=0:
            k+=1
        if k==i:
            f=True
            print(k)
        else:
            i+=1
if d==1:
    print(ma)
