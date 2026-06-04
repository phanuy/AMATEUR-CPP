def mk(a):
    s=str(a)
    d=0
    d1=0
    d2=0
    for i in s:
        if 'A'<=i<='Z':
            d+=1
    for i in s:
        if 'a'<=i<='z':
            d1+=1
    for i in s:
        if '0'<=i<='9':
            d2+=1
    if d>0 and d1>0 and d2>0 and len(s)>8:
        return True
    else:
        return False
s=str(input())
s1=s[::-1]
s2=s+s1
dem=0
b=[]
for i in range(len(s2)):
    for j in range(i+1,len(s2)+1):
        d=s2[i:j]
        if mk(d):
            b.append(d)
print(len(b))
