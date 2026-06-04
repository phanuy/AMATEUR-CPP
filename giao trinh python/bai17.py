def kthh(a,b):
    sa=0
    sb=0
    for i in range(1,a):
        if a%i==0:
            sa+=i
    for i in range(1,b):
        if b%i==0:
            sb+=i
    if sa==b and sb==a:
        return True
    else:
        return False
n=int(input())
i=n+1
f=False
while True:
    if kthh(n,i):
       print(i)
       f=True
    i+=1
    if i>2*n:
        break
if not f:
    print('khong co')
