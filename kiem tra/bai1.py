def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
n=int(input('n='))
n1=n
d=0
s=0
s1=0
d1=0
if n>2:
    while n!=0:
        i=n%10
        n=n//10
        d+=1
        s+=i
    for i in range(1,n1):
        if ktnt(i):
            s1+=i
    for j in range(n1-1,-1,-1):
        if ktnt(j):
            d1=j
            break
print(d)
print(s)
print(s1)
print(d1)
