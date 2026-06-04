n=int(input('n='))
i=1;d=0
while i<=n:
    i+=1
    if n%i==0:
        d+=1
if d==1:
    print(n,'Là số nguyên tố')
else:
    print(n,'Không phải là só nguyên tố')
