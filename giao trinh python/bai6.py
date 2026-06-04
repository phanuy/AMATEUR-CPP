def tsnt(n):
    i=2
    i=2
    while n>1:
        if n%i==0:
            return i
            n=n//i
            if n>1:
                return '.'
        else:
            i=i+1
for i in range(5):
    n=int(input())
    print(tsnt(n))
