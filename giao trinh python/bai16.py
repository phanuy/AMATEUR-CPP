n=int(input())
def ams(a):
    s=0
    n=str(a)
    for i in n:
        s+=int(i)**3
    if s==a:
        return True
    else:
        return False
for i in range(1,n):
    if ams(i):
        print(i)
