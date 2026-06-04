def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
n=int(input())
b=[]
if 0<n<10**6:
    for i in range(1,n-1):
        if ktnt(i) and ktnt(i+2):
            print(i,i+2)
            b.append(i)
            b.append(i+2)
    if len(b)<2:
        print('-1')
