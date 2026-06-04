s=input()
a1='abcdefghijklmnopqrstuvwxyz'
a=a1.upper()
a2=a1.lower()
for i in s:
    if i in a or i in a2:
        print(i,end='')
        
