def ktnt(a):
    d=0
    for i in range(2,int(a)//2+1):
        if int(a)%i==0:
            d+=1
    if d!=0:
        return False
    return True
def tich(n):
    s=str(n)
    s1=0
    for i in s:
        s1+=int(i)**2
    return s1
def all(n):
    if ktnt(tich(n)):
        return tich(n)
n=int(input())
b=[]
for i in range(n):
    s=int(input())
    if all(s):
        print(s,tich(s))
        b.append(s)
if len(b)==0:
    print(0)
