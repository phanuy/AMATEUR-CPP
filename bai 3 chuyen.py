n=int(input('n='))
A=list(map(int,input().split()))
for i in range(0,n):
    if 3*i+5 in A:
        print(i*3+5)
