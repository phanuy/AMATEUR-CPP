def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
def snt(b):
    s=str(b)
    for i in range(len(s)):
        c=int(s[:i+1])
        if not ktnt(c):
            return False
    return True
n=int(input())
a=[]
for i in range(10**(n-1),10**n-1):
    if snt(i):
        a.append(i)
print(len(a))
for i in a:
    print(i)
