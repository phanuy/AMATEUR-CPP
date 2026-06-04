t=int(input())
for i in range(t):
    s=input()
    d=0
    n=len(s)
    for i in s:
        if i=='A':
            d+=1
        if i=='B' and d>0:
            d-=1
            n-=2
        if i=='B':
            d+=1
        if i=='B':
            d-=1
            n-=2
    print(n)
