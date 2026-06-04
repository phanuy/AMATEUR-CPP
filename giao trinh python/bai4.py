for i in range(5):
    n=int(input())
    def ktnt(a):
        d=0
        for i in range(1,a):
            if a%i==0:
                d+=1
        if d==1:
            return True
        else:
            return False
    if ktnt(n):
        print('Yes')
    else:
        print('No')
