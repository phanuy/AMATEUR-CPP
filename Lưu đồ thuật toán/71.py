n=int(input('n='))
a=list(map(int,input().split()))
def doixung(n):
    while n!=0:
        i=n%10
        n=n//10
        s=s*10+i
    if s==n:
        return True
    else:
        return False
for i in a:
    if doixung(i):
        print('Mang doi xung')
    else:
        print('Khong doi xung')
