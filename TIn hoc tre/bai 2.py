A=[]
ucln=0
a=int(input('n='))
b=int(input('b='))
c=int(input('c='))
A.append(a)
A.append(b)
A.append(c)
import math
ma=max(A)
mi=min(A)
ucln=math.gcd(ma,mi)
print((ma/ucln)+(mi/ucln))
