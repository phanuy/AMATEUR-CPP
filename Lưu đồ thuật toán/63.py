a=int(input('a='))
b=int(input('b='))
x,y=a,b
while x!=y:
    if x>y:
        x=x-y
    else:
        y=y-x
print(a*b//x)
