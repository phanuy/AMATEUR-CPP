def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
def giai(T):
    s=-1
    n=len(T)
    for i in range(n):
        for j in range(i+1, n+1):
            a=T[i:j]
            if a.isdigit() and ktnt(int(a)):
                s=max(s,int(a))
    return s

T=input()
print(giai(T))
