a,b=map(int,input().split())
A=list(map(int,input().split()))
B=list(map(int,input().split()))
d=''
c=[]
e=[]
for j in B:
    d=0
    for i in A:
        if (i+j)%3==0:
            d+=1
    print(d)
