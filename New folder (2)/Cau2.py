s=input()
so= ""
so1=[]
d=1
for i in s:
    if i.isdigit():
        so+=i
    elif len(so)!=0:
        so1.append(so)
        so=""
if len(so)!=0:
    so1.append(so)
for i in so1:
    print(i)
