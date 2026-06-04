n=int(input('n='))
d=0
ma=n%10
while n!=0:
    i=n%10
    n=n//10
if i%2==0:
    print('True')
if i%2!=0:
    print('False')
