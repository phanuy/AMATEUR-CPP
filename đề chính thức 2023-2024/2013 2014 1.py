s=input()
d=0
d1=0
def tien(s):
    for i in str(s):
        a=[int(i)]
    if a==sorted(a):
        return True
    else:
        return False
for i in s:
    d+=int(i)
if d%10==9 and tien(s):
    print('la so may man')
else:
    print('khong phai la so may man')
