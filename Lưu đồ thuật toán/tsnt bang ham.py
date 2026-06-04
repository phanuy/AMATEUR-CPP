def tsnt(n):
    i=2
    print(n,'=',end=' ')
    while n>1:
        if n%i==0:
            print(i,end=' ')
            n=n//i
            if n>1:
                print('*',end=' ')
        else:
            i+=1
n=int(input('nhap n:'))
tsnt(n)
