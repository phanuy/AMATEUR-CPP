a=int(input())
b=int(input())
def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
def uoc(n):
    d=0
    for i in range(1,n+1):
        if n%i==0 and ktnt(i):
            d+=1
    return d
ma=0
h=[]
for i in range(a,b+1):
    h.append(uoc(i))
ma=max(h)
l=[]
for i in range(a,b+1):
    if uoc(i)==ma:
        l.append(i)
e=max(l)
print(e,uoc(e))
