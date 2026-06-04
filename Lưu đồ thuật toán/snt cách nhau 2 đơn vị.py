for k in range(3,10000):
    kt1, kt2=False, False
    i1=2;i2=2
    while k%i1!=0:
        i1+=1
    if i1==k:
        kt1=True
    else:
        kt1=False
    while (k+2)%i2!=0:
        i2+=1
    if i2==k+2:
        kt2=True
    else:
        kt2=False
    if kt1==True and kt2==True:
        print(k,k+2)
    
    
        
