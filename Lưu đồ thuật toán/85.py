n=int(input('Nhập tháng: '))
if n<=12:
    if n==1 or n==2 or n==3:
        print('Quý 1')
    if n==4 or n==5 or n==6:
        print('Quý 2')
    if n==7 or n==8 or n==9:
        print('Quý 3')
    if n==10 or n==11 or n==12:
        print('Quý 4')
else:
    print('Vui lòng nhập đúng số tháng!')
