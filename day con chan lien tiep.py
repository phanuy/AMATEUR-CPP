def daycon(a):
    ma=1
    ma1=1
    d=0
    c=0
    for i in range(1,len(a)):
        if a[i]>=a[i-1] and a[i]%2==0:
            ma+=1
        else:
            ma=1
        if ma>ma1:
            ma1=ma
            d=i-ma1+1
            c=i
    if ma==1:
        return -1
    else:
        return a[d:c+1]
a=list(map(int,input().split()))
print(daycon(a))
