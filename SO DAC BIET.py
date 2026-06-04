def ktnt(a):
    d=0
    for i in range(2,int(a**0.5)+1):
        if a%i==0:
            d+=1
    if d!=0:
        return False
    return True
def dx(a):
    s=str(a)
    s1=s[::-1]
    if int(s1)!=int(a):
        return False
    return True
def cnt(a):
    d=0
    for i in range(2,int(a**0.5)+1):
        if a%i==0:
            if i!=a//i:
                if ktnt(i) or ktnt(a//i):
                    d+=1
    return d
n,m=map(int,input().split())
s=0
print(cnt(88))
def db(a):
    if dx(a):
        if cnt(a)>=3:
            return True
        else:
            return False
for i in range(n,m+1):
    if db(i):
        s+=i
print(s)
