def ktnt(a):
    d=0
    for i in range(1,a):
        if a%i==0:
            d+=1
    if d==1:
        return True
    else:
        return False
t=int(input())
for i in range(t):
    n=int(input())
    d=0
    c=0
    for i in range(n):
        for j in range(n-1,-1,-1):
            if i+j==n:
                if ktnt(i) and ktnt(j):
                    d=i
                    c=j
    if c==0 and d==0:
        print('No')
    else:
        print(c,d)
