n=int(input('n='))
A=[]
kq=0
for i in range(1,n):
    A.append(i)
if n==1:
    print('1')
elif n%4!=0:
    kq=(n//4)*10+A[n%4]
    print(kq)
elif n%4==0:
    kq=(n//4)*10-2
    print(kq)
