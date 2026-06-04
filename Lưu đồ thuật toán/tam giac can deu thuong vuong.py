a=int(input('Nhập số tự nhiên a= '))
b=int(input('Nhập số tự nhiên b= '))
c=int(input('Nhập số tự nhiên c= '))
if a+b>c and a+c>b and b+c>a:
    print('Là 3 cạnh của tam giác')
    if a*a==b*b+c*c or b*b==a*a+c*c or c*c==a*a+b*b:
        print('Là tam giác vuông')
    elif a==b and b==c and c==a:
        print('Là tam giác đều')
    elif a==b or a==c or b==c:
        print('Là tam giác cân')
    elif a*a>b*b+c*c or b*b>a*a+c*c or c*c >a*a+b*b:
        print('Là tam giác tù')
    else:
        print('Là tam giác nhọn')
else:
    print('Khong phai la tam giac')
