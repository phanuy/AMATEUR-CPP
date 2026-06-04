n=int(input())
def uoc(a):
    d=1
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==3:
        return True
    else:
        return False
d=0
if 0<n<10**14:
    for i in range(1,n):
        if uoc(i):
            d+=1
print(d)
