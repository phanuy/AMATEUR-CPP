def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
n=int(input('n= '))
if ktnt(n):
    print(n,'là số nguyên tố')
else:
    print(n,'Không phải là số nguyên tố')
