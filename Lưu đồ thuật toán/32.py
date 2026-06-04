import math
def ktscp(a):
    if (round(math.sqrt(a)))**2==a:
        return True
    else:
        return False
n=int(input('n= '))
if ktscp(n):
    print(n,'là số chính phương')
else:
    print(n,'Không phải là số chính phươn')
