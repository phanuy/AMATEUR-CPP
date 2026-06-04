def uscln(a,b):
    if b==0:
        return a
    return uscln(b,a%b)
n,m=map(int,input('Nhap tu so, mau so:').split())
s=n/uscln(n,m)
s1=m/uscln(n,m)
print('Rut gon',round(s),round(s1))
