n=int(input('n='))
A=list(map(int,input().split()))
s=0
B=[]
if 1<n<10**4:
    for i in A:
        s+=i
    print(round(s/4))
