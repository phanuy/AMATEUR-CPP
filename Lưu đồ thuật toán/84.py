a=int(input('Nhập số tự nhiên a= '))
b=int(input('Nhập số tự nhiên b= '))
if a!=0:
    print('Phương trình có nghiệm= ',round(-b/a))
elif a==0 and b==0:
    print('Phương trình có vô số nghiệm')
else:
    print('Phương trình vô nghiệm')
