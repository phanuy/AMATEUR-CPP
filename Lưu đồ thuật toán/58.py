n=int(input('n='))
n2=n
d=0
while n!=0:
    i=n%10
    n=n//10
    d=d*10+i
if d==n2:
    print('True')
else:
    print('False')
    
