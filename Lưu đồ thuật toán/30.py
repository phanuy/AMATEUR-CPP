n=int(input('n= '))
s=0
for i in range(1,n):
    if n%i==0:
        s+=i
if s==n:
    print(n,'Là số hoàn hảo')
elif s!=n:
    print(n,'Không phải là số hoàn hảo')

