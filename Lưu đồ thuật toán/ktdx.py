def ktdx(n):
    temp=n
    dx=0
    while n!=0:
        i=n%10
        n=n//10
        dx=dx*10+i
    if dx==temp:
        return True
    else:
        return False
a,b=map(int,input().split())
for i in range(a,b+1):
    if ktdx(i):
        print(i,end=' ')
