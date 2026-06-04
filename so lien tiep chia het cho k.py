s=str(input())
d=''
a=[]
k=int(input())
ma=0
for i in s:
    if i.isdigit():
        d+=i
    else:
        if d!='':
            a.append(int(d))
if d!='':
    a.append(int(d))
for i in a:
    if len(str(i))>ma:
        ma=len(str(i))
print(ma)
