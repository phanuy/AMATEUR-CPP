for i in range(5):
    n=int(input())
    s=0
    def ktnt(a):
        d=0
        for i in range(1,a):
            if a%i==0:
                d+=1
        if d==1:
            return True
        else:
            return False
    for i in range(1,n+1):
        if ktnt(i):
            print(i,end=' ')
            s+=i
    print()
    print('TỔng các SNT là:',s)
