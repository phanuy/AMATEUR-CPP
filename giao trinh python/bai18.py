n=int(input())
a=[]
while n/2!=0:
    a.append(n%2)
    n=n//2
a.reverse()
for i in a:
    print(i,end='')
