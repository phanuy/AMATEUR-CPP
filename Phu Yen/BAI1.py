def tich(n):
    s=1
    n1=str(n)
    for i in n1:
        s*=int(i)
    return s
n=1
while n!=0:
    n=input()
    d=0
    s=n
    if len(str(n))==1:
        print(0)
    else:
        s=tich(n)
        while len(str(s))!=1:
            d+=1
            s=tich(s)
        print(d+1)
    
