def giai(a):
    s=0
    v=-1
    for i in range(10):
        if a[i] == '?':
            v=i+1
        else:
            s+=int(a[i])*(i+1)
    for j in range(10):
        if (s+j*v)%11==0:
            return j
    return -1
m=input()
l=giai(m)
if l!=1:
    print(l)
