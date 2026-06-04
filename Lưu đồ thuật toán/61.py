n=int(input('n='))
n2=n
cuoi=n2%10
n3=True
while n2!=0:
    cuoi1=n2%10
    n2=n2//10
    if cuoi>cuoi1:
        n3=False
        break
    else:
        cuoi=cuoi1
if n3:
    print('True')
else:
    print('False')
    
