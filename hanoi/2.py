s=input()
d=''
a=[]
for i in s:
    if i.isdigit():
        d+=i
    else:
        if d!='':
            a.append(int(d))
if d!='':
    a.append(int(d))
print(a)
