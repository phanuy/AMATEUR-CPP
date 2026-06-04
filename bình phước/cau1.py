a,b=map(int,input().split())
def tien(a,b):
    t=b-a
    s=0
    if a>=6 and b<=12:
        s=6
    elif a>=12 and b<=22:
        s=10
    return s
print(tien(a,b))
tg=b-a
s=0
if tg<4:
    s=tg*tien(a,b)
if tg==4:
    s=4*(tien(a,b))
elif tg>4:
    s=4*(tien(a,b))+(tg-4)*tien(a,b)//2
print(s)

        
