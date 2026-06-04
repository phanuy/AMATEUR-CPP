n=int(input('n='))
n2=n
s=0
s1=0
s1=0
d=0
while n!=0:
    i=n%10
    n=n//10
    s=s*10+i
    s1+=i
    d+=1
print(n2,'co',d,'chu so')
print('chu so cuoi cung la: ',n%10)
print('chu so dau tien la:',i)
print('tong cac chu so la:',s1)
print('so dao nguoc la:',s)

