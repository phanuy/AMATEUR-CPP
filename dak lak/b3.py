xau='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
s=str(input())
for i in range(0,len(s),2):
    d=s[i]
    c=s[i+1]
    l=int(xau.index(d))
    rs=int(l)+int(c)
    if rs>25:
        rs=rs-26
    print(xau[rs])

