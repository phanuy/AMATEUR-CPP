giay=int(input('Nhập số giây='))
gio=giay//3600
giay=giay%3600
phut=giay//60
giay=giay%60
print('số giây=',gio,phut,giay)
