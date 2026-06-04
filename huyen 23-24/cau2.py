def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
s=str(input())
d=0
a=[]
f=0
def ktntma(s):
    a=[]
    d=''
    ma=0
    for i in s:
        if i.isdigit():
            d+=i
        else:
            if d!= "":
                if d!= "0" and ktnt(int(d)):
                    if ma==0 or int(d)>ma:
                        ma=int(d)
                d=""
            return ma
for i in s:
    if i.isdigit():
        f+=1
print(f)
print(ktntma(s))
