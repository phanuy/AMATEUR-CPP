import math
a=int(input('a='))
b=int(input('b='))
c=int(input('c='))
cv=a+b+c
p=(a+b+c)/2
s=math.sqrt(p*(p-a)*(p-b)*(p-c))
print('Diện tích hình tam giác= ',s)
print('Chu vi hình tam giác=', cv)
