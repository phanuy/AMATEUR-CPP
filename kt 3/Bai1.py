n=int(input('n='))
d=0
n1=n
while n!=0:
    i=n%10
    n=n//10
    d+=1
print('Số',n1,'có',d,'chứ số')
s=0
s1=0
s2=0
for i in range(1,n1+1):
    s+=i**2
print('A=',s)
for i in range(1,n1+1):
    s1+=i/((i+1)*(i+2))
print('B=',round(s1,4))
