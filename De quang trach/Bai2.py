def sodacbiet(n):
    i=2
    n1=str(n)
    a=[]
    b=''
    c=[]
    s=0
    while n>1:
        if n%i==0:
            a.append(i)
            n=n//i
        else:
            i+=1
    for i in a:
        if len(str(i))>1:
            b+=str(i)
        elif len(str(i))==1:
            c.append(i)
    for i in b:
        s+=int(i)
    s=int(s)
    s1=int(sum(c))
    s2=int(s+s1)
    s3=0
    for i in n1:
        s3+=int(i)
    if s2==s3:
        return True
    else:
        return False
def timso(n):
    n+=1
    while not sodacbiet(n):
        n+=1
    return n
n=int(input())
if 10<n<10**15:
    fo=open('SODB.out','w')
    print(timso(n))
