s=input()
t=s.split()
a=[]
for i in t:
    a.append(len(i))
def daycon(a):
    ma=1
    ma1=1
    d=0
    c=0
    for i in range(1,len(a)):
        if a[i]==a[i-1]:
            ma+=1
        else:
            ma=1
        if ma>ma1:
            ma1=ma
            d=i-ma1+1
            c=i
    if ma1==1:
        return 1
    else:
        return a[d:c+1]
if daycon(a)==1:
    print(1)
elif len(daycon(a))>0:
    print(len(daycon(a)))
