s=input()
a=[]
d=0
l=False
for i in range(1,len(s)):
    if s[i]==s[i-1]:
        d+=1
        if d>=7:
            l=True
            break
    else:
        d=1
if l==True:
    print('YES')
else:
    print('NO')
