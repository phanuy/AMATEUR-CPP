def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
a=[]
s=str(input())
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        d=s[i:j]
        print(d)
        if d.isdigit() and ktnt(int(d)):
            a.append(int(d))
print(max(a))
