n=int(input())
for i in range(n):
    s=str(input())
    a=s[1:len(s)-1]
    d=len(a)
    dau=s[0]
    cuoi=s[len(s)-1]
    kq=str(dau)+str(d)+str(cuoi)
    if len(s)>10:
        print(kq)
    else:
        print(s)
