def amstrong(a):
    i=0;a1=a2=a;s=0
    while a!=0:
        n=a%10
        a=a//10
        i+=1
    while a1!=0:
        m=a1%10
        a1=a1//10
        s+=m**i
    if s==a2:
        return True
    else:
        return False
for i in range(100,10000+1):
    if amstrong(i):
        print(i,end=' ')
    
