def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=i
    if d==1:
        return True
    else:
        return False
a=list(map(int,input().split()))
d=0
for i in a:
    if ktnt(i):
        if ktnt(i)<100:
            d+=1
print(d)
    
