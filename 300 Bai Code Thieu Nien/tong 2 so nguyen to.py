def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=i
    if d==1:
        return True
    else:
        return False
n=int(input('nhap n:'))
for i in range(1,(n+1)//2+1):
    if ktnt(i) and ktnt(n-i):
        print(i,'+',n-i,'=',n)
        
