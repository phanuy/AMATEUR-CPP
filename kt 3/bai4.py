k=int(input('k='))
n=int(input('n='))
n1=n
d=0
a=[]
b=[]
c=[]
while n!=0:
    i=n%10
    n=n//10
    d+=1
if d==k:
    if k<225:
        def xoa(s):
           kq= ""
           for i in s:
               if i not in kq:
                   kq+=i
           return kq
        n1=str(n1)
        print(xoa(n1))
        n2=xoa(n1)

