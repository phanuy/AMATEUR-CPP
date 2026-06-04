def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
def beauty(n):
    while n!=0:
        i=n%10
        n=n//10
        s=i**2+n**2
        if ktnt(s):
            return True
        else:
            return False
n=int(input('n='))
