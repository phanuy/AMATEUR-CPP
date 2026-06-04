n=int(input())
def ktdx(n):
    a=n
    s=0
    while n!=0:
        i=n%10
        n=n//10
        s=s*10+i
    if s==a:
        return True
    else:
        return False
def dx(n):
    i=n+1
    while True:
        if ktdx(i):
           return i
        i+=1
print(dx(n))
