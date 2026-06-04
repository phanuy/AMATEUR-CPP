a=int(input('Nhập số tự nhiên a= '))
b=int(input('Nhập số tự nhiên b= '))
c=int(input('Nhập số tự nhiên b= '))
d=int(input('Nhập số tự nhiên b= '))
if a>=b and a>=c and a>=d:
    print(a,'Là số lớn nhất')
else:
    if b>=a and b>=c and b>=d:
        print(b,'Là số lớn nhất')
    else:
        if c>=a and c>=b and c>=d:
            print(c,'Là số lớn nhất')
        else:
            print(d,'Là số lớn nhất')
