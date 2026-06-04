n=int(input('n='))
s=0
if 0<n<500:
    if n==1:
        print('10000')
    if n>2 and n<=10:
        s=((n-1)*9000)+10000
    if n>11:
        s=n*8000
    if n>50:
        s=10000+(9000*9)+(8000*(n-10))
        c=s*0.1
        s=s-c
print(round(s))
