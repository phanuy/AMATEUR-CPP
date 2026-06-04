def uoc(a):
    d1=d2=0
    for i in range(1,a):
        if a%i==0:
            d1+=1
    for k in range(2,a):
        if a%k==0:
            d=0
            for i in range(1,k):
                if k%i==0:
                    d+=1
            if d==1:
                d2+=1
    return d1,d2
n=int(input('n='))
print(uoc(n))

    
