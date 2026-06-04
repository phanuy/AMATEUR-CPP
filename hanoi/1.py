n=int(input())
for i in range(n):
    t=int(input())
    s=0
    if t<60 and t<10:
        d='0'
        d+=str(t)
        print('08:',d)
    elif t<60 and t>=10:
        print('08:',t)
    elif t>60 and (t-60)-60<10:
        l='0'
        l+=str(t%60)
        print(8+t//60,':',l)
    elif t>60 and (t-60)-60>=10:
        print(8+t//60,':',t%60)
